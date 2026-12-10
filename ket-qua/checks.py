"""Flag cuboids for Day 24 QC using a local VF point cloud and a snapshot CSV.

Group 03096-vtv24h (Script Lead: Dinh Hong Hai, with Dang & Linh).
Extends scripts/checks_starter.py (3 baseline rules: R_DAY, R_SIZE, R_PTS) with 6 new rules (9 total):
  - R_DAY_STRICT          (E2): Robust ground estimate (rejects noise spikes/bushes), |bot - ground| > 0.16 m
  - R_NON_GROUND_PTS      (E6): Counts only non-ground points (z > ground + 0.15 m) < 5
  - R_DUP_IOU             (E6): Rotated 2D BEV-IoU > 0.30 between neighboring boxes
  - R_CLASS_SIZE_CONFLICT (E4): Car / Truck / Bus / Pedestrian / Cyclist boundaries per [R-03096-04]
  - R_YAW_PCA             (E1): 2D PCA principal-axis vs box yaw mismatch (> 25 deg, mod 180 deg)
  - R_HEADROOM            (E3): Excessive empty vertical headroom (> 0.38 m above cluster top)
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


def _corners_2d(box):
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    hl, hw = box["l"] / 2, box["w"] / 2
    return [
        (box["x"] + c * u - s * v, box["y"] + s * u + c * v)
        for u, v in ((hl, hw), (-hl, hw), (-hl, -hw), (hl, -hw))
    ]


def _poly_area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2.0


def _cross(p, q, a, b):
    dx, dy, ex, ey = q[0] - p[0], q[1] - p[1], b[0] - a[0], b[1] - a[1]
    denom = dx * ey - dy * ex
    if abs(denom) < 1e-12:
        return p
    t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / denom
    return p[0] + t * dx, p[1] + t * dy


def _clip_poly(subject, clipper):
    out = subject
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        inside = lambda p: (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax) >= 0.0
        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            if inside(q):
                if not inside(p):
                    out.append(_cross(p, q, (ax, ay), (bx, by)))
                out.append(q)
            elif inside(p):
                out.append(_cross(p, q, (ax, ay), (bx, by)))
        if not out:
            return []
    return out


def bev_iou(a, b):
    if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) > (a["l"] + b["l"]) / 2.0 + (a["w"] + b["w"]) / 2.0:
        return 0.0
    inter_poly = _clip_poly(_corners_2d(a), _corners_2d(b))
    inter = _poly_area(inter_poly) if len(inter_poly) >= 3 else 0.0
    union = a["l"] * a["w"] + b["l"] * b["w"] - inter
    return inter / union if union > 0 else 0.0


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return np.abs(c * dx + s * dy), np.abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[
            (u <= box["l"] / 2) & (v <= box["w"] / 2) & (np.abs(z - box["z"]) <= box["h"] / 2)
        ]

    def ground_z(self, box):
        """Starter 5th-percentile ground estimate in surrounding 4m ring."""
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def robust_ground_z(self, box):
        """Robust local ground estimate rejecting deep LiDAR outliers and high foliage/vehicles."""
        u, v = self.footprint(box)
        hl, hw = box["l"] / 2, box["w"] / 2
        ring = self.points[
            (u <= hl + 3.0) & (v <= hw + 3.0) & ((u > hl + 0.1) | (v > hw + 0.1)), 2
        ]
        if len(ring) < 12:
            ring = self.points[(u <= hl + 4.5) & (v <= hw + 4.5) & ((u > hl) | (v > hw)), 2]
        # Keep physically plausible road/sidewalk heights relative to ego LiDAR (-2.8 m .. -0.35 m)
        valid = ring[(ring > -2.8) & (ring < -0.35)]
        if len(valid) < 12:
            return None
        p10 = float(np.percentile(valid, 10))
        band = valid[(valid >= p10 - 0.12) & (valid <= p10 + 0.20)]
        if len(band) < 10:
            return None
        # Reject ring dominated by bushes/cars whose median is far above road elevation (-1.2 m)
        med = float(np.median(band))
        if med > -1.25 and box["cls"] in {"Car", "Truck", "Bus"}:
            return None
        return med

    def non_ground_points(self, box, margin=0.15):
        """Points inside cuboid strictly above local ground + margin."""
        pts = self.points_in_box(box)
        if len(pts) == 0:
            return pts
        g = self.robust_ground_z(box)
        if g is None:
            g = self.ground_z(box)
        if g is None:
            g = box["z"] - box["h"] / 2.0
        return pts[pts[:, 2] > g + margin]

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [
            other for other in self.boxes
            if other["id"] != box["id"]
            and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius
        ]


# --- 3 Baseline Starter Rules ---

def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(
        not low <= box[axis] <= high for axis, (low, high) in zip(("l", "w", "h"), bounds)
    ) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# --- 6 New Group Rules (03096-vtv24h) ---

def rule_day_strict(box, ctx):
    """Tighter E2 ground check (|bot - robust_ground| > 0.16 m) matching [R-03096-03] & Gold 0.20 m."""
    ground = ctx.robust_ground_z(box)
    if ground is None:
        return []
    bottom = box["z"] - box["h"] / 2.0
    return ["E2"] if abs(bottom - ground) > 0.16 else []


def rule_non_ground_pts(box, ctx):
    """Fixes starter rule_pts loophole: require >= 5 non-ground points above ground + 0.15 m ([R-03096-06])."""
    return ["E6"] if len(ctx.non_ground_points(box, margin=0.15)) < 5 else []


def rule_dup_iou(box, ctx):
    """Flag overlapping duplicate cuboids with BEV-IoU > 0.30 ([R-03096-07])."""
    for other in ctx.neighbors(box, 12.0):
        if bev_iou(box, other) > 0.30:
            return ["E6"]
    return []


def rule_class_size_conflict(box, ctx):
    """Break SIZES['Truck'] overlap and enforce [R-03096-04] & [R-03096-02] class-size boundaries."""
    cls, l, w, h = box["cls"], box["l"], box["w"], box["h"]
    if cls == "Truck" and (h < 1.85 or (l < 3.8 and h < 1.95)):
        return ["E4"]
    if cls == "Car" and (l > 5.6 or h > 2.15):
        return ["E4"]
    if cls == "Bus" and (l < 7.5 or h < 2.65):
        return ["E4"]
    if cls == "Pedestrian" and (l > 1.15 or w > 1.15):
        return ["E4"]
    if cls == "Cyclist" and (l < 1.2 and w < 0.65):
        return ["E4"]
    return []


def rule_yaw_pca(box, ctx):
    """Check elongated vehicle yaw vs 2D PCA principal axis of non-ground points (detects 25-155 deg skew).

    Uses a local circular cylinder (radius = 0.55 * l, excluding neighboring boxes) so a rotated box
    does not clip away the true vehicle axis. Note: 2D PCA is symmetric modulo 180 deg, so it catches
    perpendicular/oblique yaw errors but cannot alone distinguish 0 deg vs 180 deg head-tail flip.
    """
    if box["cls"] not in {"Car", "Truck", "Bus"}:
        return []
    g = ctx.robust_ground_z(box)
    if g is None:
        g = ctx.ground_z(box)
    if g is None:
        g = box["z"] - box["h"] / 2.0
    dx = ctx.points[:, 0] - box["x"]
    dy = ctx.points[:, 1] - box["y"]
    z = ctx.points[:, 2]
    r_max = min(box["l"] * 0.55, 6.5)
    mask = ((dx * dx + dy * dy) <= r_max * r_max) & (z > g + 0.25) & (z <= box["z"] + box["h"] / 2.0)
    # Exclude points falling inside any neighboring box to prevent cross-vehicle PCA pollution
    for other in ctx.neighbors(box, r_max + 4.0):
        ou, ov = ctx.footprint(other)
        in_other = (ou <= other["l"] / 2.0 + 0.2) & (ov <= other["w"] / 2.0 + 0.2)
        mask &= ~in_other
    pts = ctx.points[mask]
    if len(pts) < 40:
        return []
    xy = pts[:, :2] - pts[:, :2].mean(axis=0)
    cov = np.cov(xy.T)
    vals, vecs = np.linalg.eigh(cov)
    if vals[0] <= 1e-6 or vals[1] / vals[0] < 3.0:
        return []
    proj = xy @ vecs[:, 1]
    proj_min = xy @ vecs[:, 0]
    if float(proj.max() - proj.min()) < 2.5 or float(proj_min.max() - proj_min.min()) < 0.6:
        return []
    pca_yaw = math.atan2(float(vecs[1, 1]), float(vecs[0, 1]))
    diff = abs((box["yaw"] - pca_yaw + math.pi / 2) % math.pi - math.pi / 2)
    return ["E1"] if math.degrees(diff) > 25.0 else []


def rule_headroom(box, ctx):
    """Flag E3 when cuboid roof sits > 0.38 m above the highest non-ground LiDAR point (oversized height)."""
    pts = ctx.non_ground_points(box, margin=0.15)
    if len(pts) < 15:
        return []
    top = box["z"] + box["h"] / 2.0
    zmax = float(pts[:, 2].max())
    return ["E3"] if (top - zmax) > 0.38 else []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(
                    dict(box, frame=f, id=ident, cls=row["class"], occluded=row["occluded"] == "1")
                )
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {
        "khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
        "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
        "precision": hits / len(raised) if raised else None,
    }


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
