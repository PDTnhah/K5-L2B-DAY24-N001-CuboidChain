"""Flag cuboids for review using a local VF point cloud and a snapshot CSV."""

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

# Lớp xe có hướng rõ, dùng cho các luật hướng đầu.
VEHICLES = {"Car", "Truck", "Bus"}

# Ngưỡng của các luật nhóm thêm. Đổi ngưỡng thì ghi vào script_report.md.
OVERLAP_IOU = 0.30        # R_OVERLAP: hai hộp chồng nhau quá ngưỡng này là hộp trùng
AXIS_MAX_DEG = 30.0       # R_AXIS: lệch trục so với cụm điểm quá ngưỡng này là lệch hướng
AXIS_MIN_POINTS = 30      # R_AXIS: cần đủ điểm mới kết luận
AXIS_MIN_RATIO = 4.0      # R_AXIS: cụm điểm phải đủ dài (tỷ lệ trị riêng) mới có trục rõ
REVERSE_RADIUS = 15.0     # R_REVERSE: bán kính tìm xe cùng làn (m)
REVERSE_LANE = 1.5        # R_REVERSE: lệch ngang tối đa để coi là cùng làn (m)
SPILL_MIN_POINTS = 10     # R_SPILL: số điểm vật tối thiểu tràn ra ngoài hộp
SPILL_RATIO = 0.10        # R_SPILL: điểm tràn / điểm trong hộp
OCCL_MIN_POINTS = 3       # R_OCCL: số điểm trên tia để coi là bị chặn
OCCL_BLOCKED_ON = 2       # R_OCCL: occluded=0 mà ≥ số tia này (trên 5) bị chặn thì cờ


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                         for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# ---------------------------------------------------------------------------
# Luật nhóm thêm. Hàm phụ bắt đầu bằng "_" để main() không coi là luật.
# ---------------------------------------------------------------------------

def _corners(box):
    """Bốn góc BEV theo thứ tự ngược chiều kim đồng hồ."""
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    l, w = box["l"] / 2, box["w"] / 2
    return [(box["x"] + c * dx - s * dy, box["y"] + s * dx + c * dy)
            for dx, dy in ((l, w), (-l, w), (-l, -w), (l, -w))]


def _cross(a, b, p):
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


def _clip(subject, clip):
    """Sutherland-Hodgman: phần giao của đa giác subject với đa giác lồi clip."""
    out = list(subject)
    for i in range(len(clip)):
        a, b = clip[i], clip[(i + 1) % len(clip)]
        polygon, out = out, []
        for j in range(len(polygon)):
            p, q = polygon[j - 1], polygon[j]
            dp, dq = _cross(a, b, p), _cross(a, b, q)
            if dq >= 0:
                if dp < 0:
                    t = dp / (dp - dq)
                    out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
                out.append(q)
            elif dp >= 0:
                t = dp / (dp - dq)
                out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
        if not out:
            break
    return out


def _area(polygon):
    return abs(sum(polygon[i - 1][0] * polygon[i][1] - polygon[i][0] * polygon[i - 1][1]
                   for i in range(len(polygon)))) / 2


def _bev_iou(a, b):
    reach = (math.hypot(a["l"], a["w"]) + math.hypot(b["l"], b["w"])) / 2
    if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) > reach:
        return 0.0
    inter = _area(_clip(_corners(a), _corners(b)))
    union = a["l"] * a["w"] + b["l"] * b["w"] - inter
    return inter / union if union > 0 else 0.0


def _object_points(box, ctx, margin=0.0):
    """Điểm cao hơn mặt đường 0,3 m và thấp hơn nóc hộp, trong footprint nới thêm margin."""
    u, v = ctx.footprint(box)
    z = ctx.points[:, 2]
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    floor = (ground if ground is not None else bottom) + 0.3
    zmask = (z >= floor) & (z <= box["z"] + box["h"] / 2)
    inside = (u <= box["l"] / 2) & (v <= box["w"] / 2) & zmask
    if not margin:
        return inside, None
    near = (u <= box["l"] / 2 + margin) & (v <= box["w"] / 2 + margin) & zmask & ~inside
    return inside, near


def rule_overlap(box, ctx):
    """E6 hộp trùng: hai hộp cùng frame có BEV-IoU > 0,3.
    Chỉ cờ hộp có ít điểm hơn (hòa thì hộp có ID lớn hơn), vì đó thường là hộp cần xóa."""
    mine = len(ctx.points_in_box(box))
    for other in ctx.boxes:
        if other["id"] == box["id"] or _bev_iou(box, other) <= OVERLAP_IOU:
            continue
        theirs = len(ctx.points_in_box(other))
        if mine < theirs or (mine == theirs and _id_key(box["id"]) > _id_key(other["id"])):
            return ["E6"]
    return []


def _id_key(ident):
    """So ID theo số khi ID là chữ số ("10" > "9")."""
    return len(ident), ident


def rule_axis(box, ctx):
    """E1 lệch hướng: trục chính của cụm điểm xe lệch > 30° so với trục hộp (không phân biệt đầu/đuôi).
    Lấy điểm trong vòng tròn bán kính l/2 quanh tâm để hộp xoay sai vẫn gom được thân xe."""
    if box["cls"] not in VEHICLES:
        return []
    dx = ctx.points[:, 0] - box["x"]
    dy = ctx.points[:, 1] - box["y"]
    z = ctx.points[:, 2]
    ground = ctx.ground_z(box)
    floor = (ground if ground is not None else box["z"] - box["h"] / 2) + 0.3
    keep = (np.hypot(dx, dy) <= box["l"] / 2) & (z >= floor) & (z <= box["z"] + box["h"] / 2)
    if np.count_nonzero(keep) < AXIS_MIN_POINTS:
        return []
    xy = np.stack((dx[keep], dy[keep]))
    evals, evecs = np.linalg.eigh(np.cov(xy))
    if evals[1] < AXIS_MIN_RATIO * max(evals[0], 1e-6):
        return []
    axis = math.atan2(evecs[1, 1], evecs[0, 1])
    diff = abs((box["yaw"] - axis + math.pi / 2) % math.pi - math.pi / 2)
    return ["E1"] if math.degrees(diff) > AXIS_MAX_DEG else []


def rule_reverse(box, ctx):
    """E1 ngược đầu: xe cùng làn phía trước/sau (lệch ngang ≤ 1,5 m, trong 15 m) đều chạy ngược hộp này.
    Cần ít nhất 2 xe ngược chiều và không xe nào cùng chiều."""
    if box["cls"] not in VEHICLES:
        return []
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    same = opposite = 0
    for other in ctx.neighbors(box, REVERSE_RADIUS):
        if other["cls"] not in VEHICLES:
            continue
        dx, dy = other["x"] - box["x"], other["y"] - box["y"]
        if abs(-s * dx + c * dy) > REVERSE_LANE:
            continue
        delta = abs((other["yaw"] - box["yaw"] + math.pi) % (2 * math.pi) - math.pi)
        if delta < math.radians(20):
            same += 1
        elif delta > math.radians(160):
            opposite += 1
    return ["E1"] if opposite >= 2 and same == 0 else []


def rule_spill(box, ctx):
    """E7 lệch tâm (hoặc hộp hụt): nhiều điểm vật nằm sát ngay ngoài mép hộp.
    Bỏ các điểm thuộc hộp khác để xe đỗ sát nhau không bị cờ."""
    margin = 0.5 if box["cls"] in VEHICLES else 0.25
    inside, near = _object_points(box, ctx, margin)
    for other in ctx.neighbors(box, 15):
        u, v = ctx.footprint(other)
        near &= ~((u <= other["l"] / 2 + 0.1) & (v <= other["w"] / 2 + 0.1))
    n_in, n_near = int(np.count_nonzero(inside)), int(np.count_nonzero(near))
    return ["E7"] if n_near >= SPILL_MIN_POINTS and n_near >= SPILL_RATIO * max(n_in, 1) else []


def _ray_blocked(ctx, box, target, zlo, zhi):
    """Có vật cản (≥ 3 điểm cao hơn mặt đường) nằm trên tia từ LiDAR (gốc tọa độ) tới target không."""
    dist = math.hypot(*target)
    if dist < 2:
        return False
    dx, dy = target[0] / dist, target[1] / dist
    px, py, z = ctx.points[:, 0], ctx.points[:, 1], ctx.points[:, 2]
    along = px * dx + py * dy
    across = np.abs(px * dy - py * dx)
    u, v = ctx.footprint(box)
    own = (u <= box["l"] / 2 + 0.2) & (v <= box["w"] / 2 + 0.2)
    hit = ((along > 1.0) & (along < dist - 0.5) & (across < 0.2)
           & (z >= zlo) & (z <= zhi) & ~own)
    return np.count_nonzero(hit) >= OCCL_MIN_POINTS


def rule_occl(box, ctx):
    """E8 sai cờ occluded: bắn 5 tia (tâm + 4 góc BEV) từ LiDAR tới hộp.
    occluded=0 mà ≥ 2/5 tia bị chặn, hoặc occluded=1 mà không tia nào bị chặn → cờ E8."""
    ground = ctx.ground_z(box)
    zlo = (ground if ground is not None else box["z"] - box["h"] / 2) + 0.3
    zhi = box["z"] + box["h"] / 2
    targets = [(box["x"], box["y"])] + _corners(box)
    blocked = sum(_ray_blocked(ctx, box, t, zlo, zhi) for t in targets)
    if not box["occluded"] and blocked >= OCCL_BLOCKED_ON:
        return ["E8"]
    if box["occluded"] and blocked == 0:
        return ["E8"]
    return []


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
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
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
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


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
