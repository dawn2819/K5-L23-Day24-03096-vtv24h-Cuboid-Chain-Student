"""Unit tests for scripts/setup_lab.py (3-task zip setup, CSV sync, and box_id remapping)."""

import csv
import json
import os
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from scripts import setup_lab

FIELDS = setup_lab.FIELDS


class _FakeTask:
    def __init__(self, task_id, name, frames, shapes=None):
        self.id = task_id
        self.name = name
        self._frames = frames
        self._shapes = list(shapes or [])
        self._labels = {"Car": 1, "Truck": 2, "Bus": 3, "Cyclist": 4, "Pedestrian": 5}

    def get_meta(self):
        return SimpleNamespace(frames=[SimpleNamespace(name=f"{f}_pcd.pcd") for f in self._frames])

    def get_labels(self):
        return [SimpleNamespace(id=i, name=n) for n, i in self._labels.items()]

    def get_annotations(self):
        shapes = [
            SimpleNamespace(
                id=s["id"],
                type=SimpleNamespace(value=s["type"]),
                frame=s["frame"],
                label_id=s["label_id"],
                points=s["points"],
                occluded=s["occluded"],
            )
            for s in self._shapes
        ]
        return SimpleNamespace(shapes=shapes, tracks=[], tags=[])

    def download_backup(self, filename, **_kwargs):
        payload = {"name": self.name, "frames": self._frames, "shapes": self._shapes}
        Path(filename).write_text(json.dumps(payload), encoding="utf-8")
        return Path(filename)

    def update(self, values):
        if "name" in values:
            self.name = values["name"]

    def set_annotations(self, data):
        self._shapes = []
        for idx, s in enumerate(data.shapes, 100):
            self._shapes.append({
                "id": idx,
                "type": getattr(s.type, "value", s.type),
                "frame": s.frame,
                "label_id": s.label_id,
                "points": list(s.points),
                "occluded": bool(getattr(s, "occluded", False)),
            })


class _FakeClient:
    def __init__(self, tasks):
        self._tasks = tasks
        self.tasks = SimpleNamespace(
            retrieve=lambda tid: self._tasks[tid],
            create_from_backup=self._create_from_backup,
        )

    def _create_from_backup(self, filename, **_kwargs):
        payload = json.loads(Path(filename).read_text(encoding="utf-8"))
        new_id = max(self._tasks, default=0) + 1
        # Simulate CVAT assigning fresh sequential shape IDs on restore
        reindexed = [dict(s, id=i) for i, s in enumerate(payload["shapes"], 1)]
        task = _FakeTask(new_id, payload["name"], payload["frames"], reindexed)
        self._tasks[new_id] = task
        return task

    def __enter__(self):
        return self

    def __exit__(self, *_exc):
        return False


class SetupLabTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="setup-lab-")
        self.addCleanup(self.temp.cleanup)
        self.tmp = Path(self.temp.name)
        self.schedule = self.tmp / "schedule.csv"
        with self.schedule.open("w", newline="", encoding="utf-8") as handle:
            w = csv.writer(handle)
            w.writerow(["lat", "frames", "T", "K1", "K2"])
            w.writerow(["L1", "s01f00 s01f01 s01f02 s01f03 s01f04 s01f05", "Dang", "Hai", "Linh"])
            w.writerow(["L2", "s02f00 s02f01 s02f02 s02f03 s02f04 s02f05", "Hai", "Linh", "Dang"])
            w.writerow(["L3", "s03f00 s03f01 s03f02 s03f03 s03f04 s03f05", "Linh", "Dang", "Hai"])

    def test_prepare_writes_per_part_frame_files(self):
        out_dir = self.tmp / "local"
        with patch("sys.argv", ["setup_lab.py", "prepare", "--schedule", str(self.schedule), "--out-dir", str(out_dir)]):
            setup_lab.main()
        self.assertEqual((out_dir / "frames_L1.txt").read_text(encoding="utf-8").split(),
                         ["s01f00", "s01f01", "s01f02", "s01f03", "s01f04", "s01f05"])
        self.assertTrue((out_dir / "frames_L3.txt").is_file())

    def test_export_import_sync_and_map_audit(self):
        l1_frames = ["s01f00", "s01f01", "s01f02", "s01f03", "s01f04", "s01f05"]
        l1_shape = {
            "id": 77, "type": "cuboid", "frame": 0, "label_id": 1, "occluded": True,
            "points": [10.0, 2.0, -0.9, 0.0, 0.0, 0.1, 4.4, 1.8, 1.5] + [0.0] * 7,
        }
        source_client = _FakeClient({10: _FakeTask(10, "DAY24-03096-L1", l1_frames, [l1_shape])})
        target_client = _FakeClient({1: _FakeTask(1, "EXISTING-L2", ["s02f00", "s02f01", "s02f02", "s02f03", "s02f04", "s02f05"], [])})

        zip_path = self.tmp / "L1_r0_prelabel.zip"
        orig_snap = self.tmp / "r1_L1_T.csv"
        manifest = self.tmp / "manifest.json"
        with (patch.dict(os.environ, {"CVAT_PASSWORD": "fake"}),
              patch("cvat_sdk.make_client", return_value=source_client),
              patch("sys.argv", ["setup_lab.py", "export-zip", "--user", "dang", "--task", "10",
                                 "--out", str(zip_path), "--snapshot-out", str(orig_snap),
                                 "--schedule", str(self.schedule), "--manifest", str(manifest)])):
            setup_lab.main()
        self.assertTrue(zip_path.is_file())
        self.assertTrue(orig_snap.is_file())

        snap_dir = self.tmp / "imported"
        with (patch.dict(os.environ, {"CVAT_PASSWORD": "fake"}),
              patch("cvat_sdk.make_client", return_value=target_client),
              patch("sys.argv", ["setup_lab.py", "import-zip", "--user", "hai", "--zip", str(zip_path),
                                 "--rename-prefix", "DAY24-HAI", "--snapshot-dir", str(snap_dir),
                                 "--schedule", str(self.schedule), "--manifest", str(manifest)])):
            setup_lab.main()
        data = json.loads(manifest.read_text(encoding="utf-8"))
        self.assertEqual(data["L1"]["task_id"], 2)
        self.assertEqual(data["L1"]["name"], "DAY24-HAI-L1")

        # Test sync-csv updating existing task 2 and preserving occluded=1
        synced_snap = self.tmp / "synced_local.csv"
        with (patch.dict(os.environ, {"CVAT_PASSWORD": "fake"}),
              patch("cvat_sdk.make_client", return_value=target_client),
              patch("sys.argv", ["setup_lab.py", "sync-csv", "--user", "hai", "--task", "2",
                                 "--snapshot", str(orig_snap), "--out-local-snapshot", str(synced_snap)])):
            setup_lab.main()
        with synced_snap.open(newline="", encoding="utf-8") as h:
            synced_rows = list(csv.DictReader(h))
        self.assertEqual(synced_rows[0]["id"], "100")
        self.assertEqual(synced_rows[0]["occluded"], "1")

        # Reviewer logged local box_id=100; map-audit restores canonical box_id=77
        raw_audit = self.tmp / "audit_raw.csv"
        mapped_audit = self.tmp / "audit_mapped.csv"
        with raw_audit.open("w", newline="", encoding="utf-8") as h:
            w = csv.writer(h)
            w.writerow(["round", "lat", "frame", "box_id", "luot", "ma_loi"])
            w.writerow(["1", "L1", "s01f00", "100", "2", "E2"])
            w.writerow(["1", "L1", "s01f00", "", "2", "E5"])
        with patch("sys.argv", ["setup_lab.py", "map-audit", str(raw_audit),
                                "--source-snapshot", str(synced_snap),
                                "--target-snapshot", str(orig_snap),
                                "--out", str(mapped_audit)]):
            setup_lab.main()
        with mapped_audit.open(newline="", encoding="utf-8") as h:
            mapped_rows = list(csv.DictReader(h))
        self.assertEqual(mapped_rows[0]["box_id"], "77")
        self.assertEqual(mapped_rows[1]["box_id"], "")


if __name__ == "__main__":
    unittest.main()
