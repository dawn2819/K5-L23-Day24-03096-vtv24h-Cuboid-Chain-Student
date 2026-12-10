"""Helper CLI to set up all 3 Day 24 tasks across 3 members' local CVAT instances.

Supports:
  prepare     Read ket-qua/schedule.csv, write local/frames_L1..L3.txt, and print Day 14 commands.
  export-zip  Export a CVAT 3D task backup (.zip) and optional snapshot CSV for teammates.
  import-zip  Import teammate .zip backup(s) into local CVAT so each member has all 3 tasks (L1..L3).
  sync-csv    Push a teammate's snapshot CSV into an existing local CVAT task (replacing current shapes).
  map-audit   Remap audit_log box_id values to match a target snapshot by BEV-IoU when tasks were moved via .zip.
"""

import argparse
import csv
import getpass
import json
import math
import os
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts import prelabel as pl  # noqa: E402

FIELDS = list(pl.FIELDS)
DEFAULT_SCHEDULE = ROOT / "ket-qua" / "schedule.csv"
DEFAULT_MANIFEST = ROOT / "local" / "cvat_tasks.json"


def _cvat_secret():
    return os.environ.get("CVAT_PASSWORD") or getpass.getpass("Mật khẩu CVAT: ")


def _load_schedule_rows(schedule_path):
    with schedule_path.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))
    if not rows or not {"lat", "frames", "T", "K1", "K2"} <= set(rows[0].keys()):
        raise ValueError(f"{schedule_path}: thiếu cột bắt buộc lat, frames, T, K1, K2")
    return rows


def _task_frames(task):
    meta = task.get_meta()
    return [Path(frame.name).stem.removesuffix("_pcd") for frame in meta.frames]


def _export_task_rows(task):
    annotation = task.get_annotations()
    if annotation.tracks or annotation.tags:
        raise ValueError("Task phải ở chế độ Shape (không có track/tag) theo quy ước Day 24")
    frames = _task_frames(task)
    labels = {label.id: label.name for label in task.get_labels()}
    rows = []
    for shape in annotation.shapes:
        offset = shape.frame
        if getattr(shape.type, "value", shape.type) != "cuboid" or len(shape.points) != 16 or not 0 <= offset < len(frames):
            raise ValueError("Task có hình dạng hoặc frame ngoài quy ước Day 24")
        x, y, z, rx, ry, yaw, length, width, height = shape.points[:9]
        if (abs(rx) > 1e-6 or abs(ry) > 1e-6
                or not all(map(math.isfinite, shape.points[:9])) or min(length, width, height) <= 0):
            raise ValueError("Cuboid phải thẳng đứng và có kích thước dương")
        rows.append((
            frames[offset], shape.id, labels[shape.label_id],
            x, y, z, length, width, height, yaw % math.tau, int(bool(shape.occluded)),
        ))
    return sorted(rows), frames


def _write_snapshot(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(FIELDS)
        writer.writerows(rows)


def _update_manifest(manifest_path, part, task_id, name, frames, source):
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    data = {}
    if manifest_path.is_file():
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    data[part] = {"task_id": task_id, "name": name, "frames": frames, "source": source}
    manifest_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _infer_part(frames, schedule_path):
    if not schedule_path.is_file():
        return None
    fset = set(frames)
    for row in _load_schedule_rows(schedule_path):
        if set(row["frames"].split()) == fset:
            return row["lat"]
    return None


def cmd_prepare(args):
    rows = _load_schedule_rows(args.schedule)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    print(f"Đã đọc lịch: {args.schedule}")
    for row in rows:
        part = row["lat"]
        frames = row["frames"].split()
        frame_file = args.out_dir / f"frames_{part}.txt"
        frame_file.write_text("\n".join(frames) + "\n", encoding="utf-8")
        print(f"\n[{part}] T={row['T']} | K1={row['K1']} | K2={row['K2']} -> {frame_file}")
        print(f"  1) Tạo task CVAT từ repo Day 14:")
        print(f"     python scripts/vf_cvat.py prelabel --student DAY24-03096-{part} --task {part} "
              f'--data "{args.data_vf}" --frames "{frame_file.resolve()}" --host {args.host} --user TEN_CVAT')
        print(f"  2) Chạy PointPillars Day 14 -> local/pp_{part}.json:")
        print(f"     python scripts/pp_prelabel.py --data \"{args.data_vf}\" --frames \"{frame_file.resolve()}\" --out local/pp_{part}.json")
        print(f"  3) Đẩy pre-label & xuất r0 + xuất file .zip chia sẻ cho nhóm:")
        print(f"     python scripts/prelabel.py to-csv local/pp_{part}.json --out local/pre_{part}.csv")
        print(f"     python scripts/prelabel.py push local/pre_{part}.csv --host {args.host} --user TEN_CVAT --task <TASK_ID_{part}>")
        print(f"     python scripts/export_snapshot.py --host {args.host} --user TEN_CVAT --task <TASK_ID_{part}> --out ket-qua/snapshots/r0_{part}.csv")
        print(f"     python scripts/setup_lab.py export-zip --host {args.host} --user TEN_CVAT --task <TASK_ID_{part}> --out local/zips/{part}_r0_prelabel.zip")


def cmd_export_zip(args):
    from cvat_sdk import make_client

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with make_client(args.host, credentials=(args.user, _cvat_secret())) as client:
        task = client.tasks.retrieve(args.task)
        task.download_backup(args.out)
        rows, frames = _export_task_rows(task)
        part = args.part or _infer_part(frames, args.schedule) or f"task_{args.task}"
        if args.snapshot_out:
            _write_snapshot(args.snapshot_out, rows)
            print(f"Đã xuất snapshot ({len(rows)} cuboid) -> {args.snapshot_out}")
        _update_manifest(args.manifest, part, task.id, getattr(task, "name", part), frames, str(args.out))
    print(f"Đã xuất backup task #{args.task} ({part}, {len(rows)} cuboid, {len(frames)} frame) -> {args.out}")


def cmd_import_zip(args):
    from cvat_sdk import make_client

    zip_paths = list(args.zips or [])
    if args.zip_dir:
        zip_paths.extend(sorted(args.zip_dir.glob("*.zip")))
    if not zip_paths:
        raise ValueError("Cần ít nhất một tệp .zip qua --zip hoặc thư mục chứa .zip qua --zip-dir")
    for zp in zip_paths:
        if not zp.is_file():
            raise FileNotFoundError(f"Không tìm thấy tệp backup: {zp}")

    with make_client(args.host, credentials=(args.user, _cvat_secret())) as client:
        for zp in zip_paths:
            task = client.tasks.create_from_backup(zp)
            rows, frames = _export_task_rows(task)
            part = _infer_part(frames, args.schedule) or zp.stem
            if args.rename_prefix:
                new_name = f"{args.rename_prefix}-{part}"
                task.update({"name": new_name})
            else:
                new_name = getattr(task, "name", part)
            _update_manifest(args.manifest, part, task.id, new_name, frames, str(zp))
            print(f"Đã import {zp.name} -> Task ID={task.id} | Phần việc={part} | {len(frames)} frame | {len(rows)} cuboid")
            if args.snapshot_dir:
                snap_path = args.snapshot_dir / f"{part}_imported.csv"
                _write_snapshot(snap_path, rows)
                print(f"  Snapshot cục bộ (ID CVAT trên máy này) -> {snap_path}")


def cmd_sync_csv(args):
    from cvat_sdk import make_client, models

    boxes = pl.read_snapshot(args.snapshot)
    with make_client(args.host, credentials=(args.user, _cvat_secret())) as client:
        task = client.tasks.retrieve(args.task)
        meta = task.get_meta()
        index = {Path(f.name).stem.removesuffix("_pcd"): i for i, f in enumerate(meta.frames)}
        labels = {label.name: label.id for label in task.get_labels()}
        shapes, skipped = [], 0
        for b in boxes:
            if b["frame"] not in index or b["cls"] not in labels:
                skipped += 1
                continue
            points = [b["x"], b["y"], b["z"], 0.0, 0.0, b["yaw"], b["l"], b["w"], b["h"]] + [0.0] * 7
            shapes.append(models.LabeledShapeRequest(
                type="cuboid",
                frame=index[b["frame"]],
                label_id=labels[b["cls"]],
                points=points,
                occluded=bool(int(b["occluded"])),
            ))
        task.set_annotations(models.LabeledDataRequest(shapes=shapes))
        rows, frames = _export_task_rows(task)
    print(f"Đã đồng bộ {len(shapes)} cuboid vào Task #{args.task} (bỏ qua {skipped}).")
    if args.out_local_snapshot:
        _write_snapshot(args.out_local_snapshot, rows)
        print(f"Đã lưu bản đối chiếu ID cục bộ -> {args.out_local_snapshot}")
    else:
        print("Lưu ý: CVAT cấp shape.id mới trên máy này. Hãy xuất snapshot cục bộ hoặc chạy map-audit trước khi chạy script_eval.py.")


def cmd_map_audit(args):
    src_boxes = pl.read_snapshot(args.source_snapshot)
    tgt_boxes = pl.read_snapshot(args.target_snapshot)
    id_map = {}
    frames = sorted({b["frame"] for b in src_boxes} | {b["frame"] for b in tgt_boxes})
    for frame in frames:
        s_list = [b for b in src_boxes if b["frame"] == frame]
        t_list = [b for b in tgt_boxes if b["frame"] == frame]
        pairs = sorted(
            ((pl.bev_iou(a, b), i, j) for i, a in enumerate(s_list) for j, b in enumerate(t_list)
             if a["cls"] == b["cls"] and abs(a["z"] - b["z"]) <= 0.2),
            reverse=True,
        )
        used_s, used_t = set(), set()
        for iou, i, j in pairs:
            if iou < args.min_iou:
                break
            if i not in used_s and j not in used_t:
                used_s.add(i)
                used_t.add(j)
                id_map[(frame, s_list[i]["id"])] = t_list[j]["id"]

    with args.audit.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        fieldnames = list(reader.fieldnames or [])
        if not {"frame", "box_id"} <= set(fieldnames):
            raise ValueError("Audit log thiếu cột frame hoặc box_id")
        rows = list(reader)

    mapped, unmatched = 0, 0
    for row in rows:
        if args.lat and row.get("lat") != args.lat:
            continue
        if args.luot and row.get("luot") != str(args.luot):
            continue
        bid = row["box_id"].strip()
        if not bid:
            continue
        key = (row["frame"], bid)
        if key in id_map:
            row["box_id"] = id_map[key]
            mapped += 1
        else:
            unmatched += 1

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Đã ánh xạ {mapped} dòng audit (chưa khớp ID: {unmatched}) -> {args.out}")


def build_parser():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_prep = sub.add_parser("prepare", help="Tách local/frames_L1..L3.txt và in lệnh tạo task Day 14")
    p_prep.add_argument("--schedule", type=Path, default=DEFAULT_SCHEDULE)
    p_prep.add_argument("--out-dir", type=Path, default=ROOT / "local")
    p_prep.add_argument("--data-vf", default="Data-VF")
    p_prep.add_argument("--host", default="http://localhost:8080")
    p_prep.set_defaults(run=cmd_prepare)

    p_exp = sub.add_parser("export-zip", help="Xuất CVAT Task Backup (.zip) để gửi cho thành viên khác")
    p_exp.add_argument("--host", default="http://localhost:8080")
    p_exp.add_argument("--user", required=True)
    p_exp.add_argument("--task", type=int, required=True)
    p_exp.add_argument("--out", type=Path, required=True)
    p_exp.add_argument("--part", help="L1, L2 hoặc L3 (tự dò từ schedule.csv nếu bỏ trống)")
    p_exp.add_argument("--snapshot-out", type=Path, help="Xuất kèm snapshot CSV")
    p_exp.add_argument("--schedule", type=Path, default=DEFAULT_SCHEDULE)
    p_exp.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    p_exp.set_defaults(run=cmd_export_zip)

    p_imp = sub.add_parser("import-zip", help="Import file .zip backup từ thành viên khác vào CVAT local")
    p_imp.add_argument("--host", default="http://localhost:8080")
    p_imp.add_argument("--user", required=True)
    p_imp.add_argument("--zip", dest="zips", action="append", type=Path, help="Đường dẫn file .zip (lặp được nhiều lần)")
    p_imp.add_argument("--zip-dir", type=Path, help="Thư mục chứa các file .zip cần import")
    p_imp.add_argument("--rename-prefix", help="Đặt lại tiền tố tên task sau import (vd: DAY24-03096)")
    p_imp.add_argument("--snapshot-dir", type=Path, help="Tùy chọn xuất snapshot CSV sau khi import")
    p_imp.add_argument("--schedule", type=Path, default=DEFAULT_SCHEDULE)
    p_imp.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    p_imp.set_defaults(run=cmd_import_zip)

    p_sync = sub.add_parser("sync-csv", help="Ghi đè annotation từ snapshot CSV vào task đã import trên CVAT")
    p_sync.add_argument("--host", default="http://localhost:8080")
    p_sync.add_argument("--user", required=True)
    p_sync.add_argument("--task", type=int, required=True)
    p_sync.add_argument("--snapshot", type=Path, required=True)
    p_sync.add_argument("--out-local-snapshot", type=Path, help="Lưu snapshot với shape.id mới của máy này")
    p_sync.set_defaults(run=cmd_sync_csv)

    p_map = sub.add_parser("map-audit", help="Ánh xạ box_id trong audit_log khi import .zip sang máy khác")
    p_map.add_argument("audit", type=Path)
    p_map.add_argument("--source-snapshot", type=Path, required=True, help="Snapshot máy người kiểm")
    p_map.add_argument("--target-snapshot", type=Path, required=True, help="Snapshot chuẩn đối chiếu (T hoặc K1)")
    p_map.add_argument("--lat", help="Chỉ ánh xạ phần việc L1/L2/L3")
    p_map.add_argument("--luot", type=int, choices=(2, 3), help="Chỉ ánh xạ lượt 2 hoặc 3")
    p_map.add_argument("--min-iou", type=float, default=0.85)
    p_map.add_argument("--out", type=Path, required=True)
    p_map.set_defaults(run=cmd_map_audit)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    try:
        args.run(args)
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")


if __name__ == "__main__":
    main()
