"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes, lot_name=None, other_summaries=None):
        self.lot_dir = Path(lot_dir)
        self.lot_name = lot_name
        self.other_summaries = other_summaries or {}
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}
        self._points_in_cache = {}
        self._ground_z_cache = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        key = id(box)
        if key not in self._points_in_cache:
            pts, u, v = self.footprint(box)
            self._points_in_cache[key] = pts[
                (u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)
            ]
        return self._points_in_cache[key]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        key = id(box)
        if key not in self._ground_z_cache:
            pts, u, v = self.footprint(box)
            l, w = box["l"] / 2, box["w"] / 2
            z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
            if len(z) < 12:
                self._ground_z_cache[key] = None
            else:
                ground = float(np.percentile(z, 5))
                if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
                    self._ground_z_cache[key] = None
                else:
                    self._ground_z_cache[key] = ground
        return self._ground_z_cache[key]

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


def angle_diff_deg(a, b):
    """Smallest angle between two yaws in degrees, in [0, 180]."""
    return math.degrees(abs((a - b + math.pi) % math.tau - math.pi))


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


def vec_aligned_rate(vectors, ref_x, ref_y, max_deg=45.0):
    """Fraction of non-zero 2D vectors within ±max_deg of (ref_x, ref_y)."""
    ref_mag = math.hypot(ref_x, ref_y)
    if not vectors or ref_mag <= 1e-6:
        return 0.0
    cos_thresh = math.cos(math.radians(max_deg))
    hits = 0
    for vx, vy in vectors:
        mag = math.hypot(vx, vy)
        if mag > 1e-6 and (vx * ref_x + vy * ref_y) / (mag * ref_mag) >= cos_thresh:
            hits += 1
    return hits / len(vectors)


def other_median(ctx, *keys):
    """Median of a nested metric across the other lots in ctx.other_summaries."""
    vals = []
    for summary in ctx.other_summaries.values():
        cur = summary
        for k in keys:
            if not isinstance(cur, dict) or k not in cur:
                cur = None
                break
            cur = cur[k]
        if cur is not None:
            vals.append(cur)
    return statistics.median(vals) if vals else None


def lot_summary(boxes, ctx):
    """Precompute per-lot summary metrics for cross-lot comparison (audit_plan.md)."""
    by_class = {}
    for cls, bounds in SIZES.items():
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        dz_ground = [base(b) - g for b in group if (g := ctx.ground_z(b)) is not None]
        inside = sum(
            all(low <= b[k] <= high for k, (low, high) in zip("lwh", bounds))
            for b in group
        )
        xy_vecs = []
        for b in group:
            pts = ctx.points_in(b)
            if len(pts) >= 20:
                xy_vecs.append((b["x"] - float(pts[:, 0].mean()), b["y"] - float(pts[:, 1].mean())))
        e2 = sum(bool(rule_base(b, ctx)) for b in group)
        e3 = sum(bool(rule_size(b, ctx)) for b in group)
        e6 = sum(bool(rule_points(b, ctx)) for b in group)
        entry = {
            "n": len(group),
            "median_base": statistics.median(base(b) for b in group),
            "n_ground": len(dz_ground),
            "median_dz_ground": statistics.median(dz_ground) if dz_ground else None,
            "median_l": statistics.median(b["l"] for b in group),
            "median_w": statistics.median(b["w"] for b in group),
            "median_h": statistics.median(b["h"] for b in group),
            "in_table_rate": inside / len(group),
            "n_xy": len(xy_vecs),
            "median_dx": statistics.median(v[0] for v in xy_vecs) if xy_vecs else None,
            "median_dy": statistics.median(v[1] for v in xy_vecs) if xy_vecs else None,
            "e2_rate": e2 / len(group),
            "e3_rate": e3 / len(group),
            "e6_rate": e6 / len(group),
        }
        by_class[cls] = entry

    cyclist_diffs = []
    for b in boxes:
        if b["label"] != "Cyclist":
            continue
        cars = [o for o in ctx.neighbors(b, 8.0) if o["label"] == "Car"]
        if not cars:
            continue
        nearest = min(cars, key=lambda o: math.hypot(o["x"] - b["x"], o["y"] - b["y"]))
        cyclist_diffs.append(angle_diff_deg(b["yaw"], nearest["yaw"]))
    yaw_info = {
        "n_paired": len(cyclist_diffs),
        "flipped_rate": (sum(d > 135.0 for d in cyclist_diffs) / len(cyclist_diffs)) if cyclist_diffs else None,
        "perp_rate": (sum(45.0 <= d <= 135.0 for d in cyclist_diffs) / len(cyclist_diffs)) if cyclist_diffs else None,
    }
    total = len(boxes) or 1
    overall_e = {
        "e2_rate": sum(bool(rule_base(b, ctx)) for b in boxes) / total,
        "e3_rate": sum(bool(rule_size(b, ctx)) for b in boxes) / total,
        "e6_rate": sum(bool(rule_points(b, ctx)) for b in boxes) / total,
    }
    return {"by_class": by_class, "yaw": yaw_info, "overall_e": overall_e}


# ---- Lot rules (aligned with ket-qua/audit_plan.md). Each returns {"flag", "type", "evidence"}. ----

def batch_rule_base(lot, ctx):
    """H1 · L-Z: median(base - ground_z) of Car (primary) vs 0 and vs median of other 5 lots."""
    evidence, flag = {}, False
    for cls, ref in REF_BASE.items():
        group = [b for b in lot if b["label"] == cls]
        if len(group) < 5:
            continue
        key = cls.lower()
        med_base = round(statistics.median(base(b) for b in group), 3)
        evidence[f"n_{key}"] = len(group)
        evidence[f"median_base_{key}"] = med_base
        evidence[f"ref_{key}"] = ref
        evidence[f"diff_ref_{key}"] = round(med_base - ref, 3)

        dz_ground = [base(b) - g for b in group if (g := ctx.ground_z(b)) is not None]
        if len(dz_ground) >= 5:
            med_dz = round(statistics.median(dz_ground), 3)
            evidence[f"n_ground_{key}"] = len(dz_ground)
            evidence[f"median_dz_ground_{key}"] = med_dz
            other_dz = other_median(ctx, "by_class", cls, "median_dz_ground")
            if other_dz is not None:
                evidence[f"other_median_dz_ground_{key}"] = round(other_dz, 3)
                evidence[f"diff_other_dz_{key}"] = round(med_dz - other_dz, 3)
            # Per audit_plan.md H1: Car is primary (Pedestrian/Truck/Bus <=14 are auxiliary only).
            if cls == "Car" and len(group) >= 10:
                diff_other_ok = True if other_dz is None else abs(med_dz - other_dz) > 0.20
                if abs(med_dz) > 0.30 and diff_other_ok:
                    flag = True
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def batch_rule_size(lot, ctx):
    """H2 · L-SIZE: median (l, w, h) ratio vs other 5 lots ([0.92, 1.08]) or Table 4.3 drop >= 20pp."""
    evidence, flag = {}, False
    for cls, bounds in SIZES.items():
        group = [b for b in lot if b["label"] == cls]
        if len(group) < 5:
            continue
        key = cls.lower()
        meds = {k: round(statistics.median(b[k] for b in group), 3) for k in "lwh"}
        inside = sum(
            all(low <= b[k] <= high for k, (low, high) in zip("lwh", bounds))
            for b in group
        )
        in_rate = round(inside / len(group), 3)
        evidence[f"n_{key}"] = len(group)
        evidence[f"median_lwh_{key}"] = [meds["l"], meds["w"], meds["h"]]
        evidence[f"in_table_rate_{key}"] = in_rate

        ratios = {}
        for dim in "lwh":
            other_dim = other_median(ctx, "by_class", cls, f"median_{dim}")
            if other_dim and other_dim > 0:
                ratios[dim] = round(meds[dim] / other_dim, 3)
        if ratios:
            evidence[f"ratio_vs_other_{key}"] = ratios
        other_in = other_median(ctx, "by_class", cls, "in_table_rate")
        if other_in is not None:
            evidence[f"other_in_table_rate_{key}"] = round(other_in, 3)
            evidence[f"diff_in_table_rate_{key}"] = round(in_rate - other_in, 3)

        # Per audit_plan.md H2 + Table 4.3 guard: avoid flagging a lot whose medians are inside Table 4.3 (e.g. lo2).
        out_dims = [
            k for k, (low, high) in zip("lwh", bounds) if not (low <= meds[k] <= high)
        ]
        if out_dims:
            evidence[f"out_dims_{key}"] = out_dims
        is_primary = (cls == "Car" and len(group) >= 10) or (cls == "Cyclist" and len(group) >= 20)
        if is_primary:
            bad_ratio = any(r < 0.92 or r > 1.08 for r in ratios.values())
            bad_in_rate = (other_in is not None) and ((other_in - in_rate) >= 0.20)
            violates_table = bool(out_dims) or in_rate < 0.20
            if ((bad_ratio or bad_in_rate) and violates_table) or (not ratios and bool(out_dims)):
                flag = True
    return {"flag": flag, "type": "L-SIZE" if flag else "L-NONE", "evidence": evidence}


def shift_point_gain(group, ctx):
    """Coarse grid search for world (dx, dy) correction maximizing points inside boxes."""
    pre = []
    for b in group:
        pts = ctx.points(b["frame"])
        m = (
            (np.abs(pts[:, 0] - b["x"]) <= b["l"] + 1.0)
            & (np.abs(pts[:, 1] - b["y"]) <= b["l"] + 1.0)
            & (np.abs(pts[:, 2] - b["z"]) <= b["h"] / 2)
        )
        if np.any(m):
            pre.append((b, pts[m, :2]))
    if not pre:
        return 0, 0, 0.0, (0.0, 0.0)

    def count_in(sdx, sdy):
        tot = 0
        for b, p in pre:
            dx = p[:, 0] - (b["x"] + sdx)
            dy = p[:, 1] - (b["y"] + sdy)
            c, s = math.cos(b["yaw"]), math.sin(b["yaw"])
            u = np.abs(c * dx + s * dy)
            v = np.abs(-s * dx + c * dy)
            tot += int(np.count_nonzero((u <= b["l"] / 2) & (v <= b["w"] / 2)))
        return tot

    base_cnt = count_in(0.0, 0.0)
    best_cnt, best_shift = base_cnt, (0.0, 0.0)
    grid = (-0.6, -0.4, -0.2, 0.0, 0.2, 0.4, 0.6)
    for sdx in grid:
        for sdy in grid:
            cnt = count_in(sdx, sdy)
            if cnt > best_cnt:
                best_cnt, best_shift = cnt, (sdx, sdy)
    gain = (best_cnt - base_cnt) / max(base_cnt, 1)
    return base_cnt, best_cnt, round(gain, 3), best_shift


def batch_rule_xy(lot, ctx):
    """H3 · L-XY: box-vs-points_in centroid offset and world-shift point-capture gain across Car & Cyclist."""
    evidence, flag = {}, False
    gains = {}
    shifts = {}
    cyc_strong = False
    for cls in ("Car", "Cyclist"):
        group = [b for b in lot if b["label"] == cls]
        if len(group) < 5:
            continue
        key = cls.lower()
        vecs = []
        for b in group:
            pts = ctx.points_in(b)
            if len(pts) >= 20:
                vecs.append((b["x"] - float(pts[:, 0].mean()), b["y"] - float(pts[:, 1].mean())))
        if len(vecs) >= 5:
            med_dx = statistics.median(v[0] for v in vecs)
            med_dy = statistics.median(v[1] for v in vecs)
            med_mag = math.hypot(med_dx, med_dy)
            same_dir_raw = vec_aligned_rate(vecs, med_dx, med_dy, 45.0)
            evidence[f"n_xy_{key}"] = len(vecs)
            evidence[f"median_dx_{key}"] = round(med_dx, 3)
            evidence[f"median_dy_{key}"] = round(med_dy, 3)
            evidence[f"median_xy_mag_{key}"] = round(med_mag, 3)
            evidence[f"same_dir_rate_{key}"] = round(same_dir_raw, 3)

            other_dx = other_median(ctx, "by_class", cls, "median_dx")
            other_dy = other_median(ctx, "by_class", cls, "median_dy")
            diff_mag = None
            same_dir_diff = None
            if other_dx is not None and other_dy is not None:
                ddx, ddy = med_dx - other_dx, med_dy - other_dy
                diff_mag = math.hypot(ddx, ddy)
                rel_vecs = [(vx - other_dx, vy - other_dy) for vx, vy in vecs]
                same_dir_diff = vec_aligned_rate(rel_vecs, ddx, ddy, 45.0)
                evidence[f"other_median_xy_{key}"] = [round(other_dx, 3), round(other_dy, 3)]
                evidence[f"diff_xy_vs_other_{key}"] = [round(ddx, 3), round(ddy, 3)]
                evidence[f"diff_xy_mag_{key}"] = round(diff_mag, 3)
                evidence[f"same_dir_diff_rate_{key}"] = round(same_dir_diff, 3)

            if cls == "Car" and len(vecs) >= 10:
                if diff_mag is None:
                    if med_mag > 0.30 and same_dir_raw >= 0.60:
                        flag = True
                elif (med_mag > 0.30 and same_dir_raw >= 0.60 and diff_mag > 0.20) or (
                    diff_mag > 0.30 and same_dir_diff >= 0.60
                ):
                    flag = True
            if cls == "Cyclist" and diff_mag is not None and diff_mag >= 0.20 and same_dir_diff >= 0.65:
                cyc_strong = True

        base_cnt, best_cnt, gain, best_shift = shift_point_gain(group, ctx)
        evidence[f"shift_base_pts_{key}"] = base_cnt
        evidence[f"shift_best_pts_{key}"] = best_cnt
        evidence[f"shift_gain_{key}"] = gain
        evidence[f"best_fix_xy_{key}"] = [best_shift[0], best_shift[1]]
        gains[cls] = gain
        shifts[cls] = best_shift

    # Consistent world (dx, dy) shift across both Car and Cyclist (catches larger shifts where points_in is clipped).
    if gains.get("Car", 0.0) >= 0.25 and gains.get("Cyclist", 0.0) >= 0.25:
        sx1, sy1 = shifts["Car"]
        sx2, sy2 = shifts["Cyclist"]
        m1, m2 = math.hypot(sx1, sy1), math.hypot(sx2, sy2)
        if m1 >= 0.25 and m2 >= 0.25 and (sx1 * sx2 + sy1 * sy2) / (m1 * m2) >= 0.5:
            flag = True
    if cyc_strong and gains.get("Cyclist", 0.0) >= 0.30:
        flag = True
    return {"flag": flag, "type": "L-XY" if flag else "L-NONE", "evidence": evidence}


def batch_rule_yaw(lot, ctx):
    """H4 · L-YAW: Cyclist yaw diff >135 deg vs nearest Car within 8 m + lane-heading check (confirm on camera)."""
    evidence, flag = {}, False
    diffs = []
    lane_diffs = []
    for b in lot:
        if b["label"] != "Cyclist":
            continue
        lane_yaw = 0.0 if b["y"] < 0 else math.pi
        lane_diffs.append(angle_diff_deg(b["yaw"], lane_yaw))
        cars = [o for o in ctx.neighbors(b, 8.0) if o["label"] == "Car"]
        if not cars:
            continue
        nearest = min(cars, key=lambda o: math.hypot(o["x"] - b["x"], o["y"] - b["y"]))
        diffs.append(angle_diff_deg(b["yaw"], nearest["yaw"]))

    lane_align_rate = lane_flip_rate = None
    if lane_diffs:
        lane_align_rate = sum(d < 60.0 for d in lane_diffs) / len(lane_diffs)
        lane_flip_rate = sum(d > 120.0 for d in lane_diffs) / len(lane_diffs)
        evidence["n_cyclist_total"] = len(lane_diffs)
        evidence["cyclist_lane_align_rate"] = round(lane_align_rate, 3)
        evidence["cyclist_lane_flip_rate"] = round(lane_flip_rate, 3)

    if diffs:
        n_paired = len(diffs)
        n_flipped = sum(d > 135.0 for d in diffs)
        n_perp = sum(45.0 <= d <= 135.0 for d in diffs)
        flipped_rate = n_flipped / n_paired
        perp_rate = n_perp / n_paired
        evidence["n_cyclist_paired_8m"] = n_paired
        evidence["n_cyclist_flipped_gt135"] = n_flipped
        evidence["cyclist_flipped_rate"] = round(flipped_rate, 3)
        evidence["cyclist_perp_rate"] = round(perp_rate, 3)
        other_flip = other_median(ctx, "yaw", "flipped_rate")
        if other_flip is not None:
            diff_flip = flipped_rate - other_flip
            evidence["other_median_flipped_rate"] = round(other_flip, 3)
            evidence["diff_flipped_rate"] = round(diff_flip, 3)
            if (n_paired >= 20 and diff_flip >= 0.25) or (
                n_paired >= 15
                and diff_flip >= 0.20
                and lane_flip_rate is not None
                and lane_flip_rate >= 0.50
                and lane_align_rate <= 0.20
            ):
                flag = True
        elif n_paired >= 20 and flipped_rate >= 0.45:
            flag = True

    # Secondary diagnostic: Car width vs length point span (90 deg rotation clue).
    car_perp = []
    for b in lot:
        if b["label"] != "Car":
            continue
        pts = ctx.points_in(b)
        if len(pts) < 20:
            continue
        dx, dy = pts[:, 0] - b["x"], pts[:, 1] - b["y"]
        c, s = math.cos(b["yaw"]), math.sin(b["yaw"])
        u = c * dx + s * dy
        v = -s * dx + c * dy
        u_span = float(np.percentile(u, 95) - np.percentile(u, 5))
        v_span = float(np.percentile(v, 95) - np.percentile(v, 5))
        car_perp.append(v_span > u_span)
    if len(car_perp) >= 5:
        evidence["n_car_span_checked"] = len(car_perp)
        evidence["car_v_gt_u_rate"] = round(sum(car_perp) / len(car_perp), 3)

    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE", "evidence": evidence}


def batch_rule_e_rates(lot, ctx):
    """Box-level E-code flag rates per class and overall vs other 5 lots (diagnostic summary)."""
    evidence = {}
    if not lot:
        return {"flag": False, "type": "L-NONE", "evidence": evidence}
    rules = (("e2", rule_base), ("e3", rule_size), ("e6", rule_points))
    overall = {}
    for code, fn in rules:
        rate = sum(bool(fn(b, ctx)) for b in lot) / len(lot)
        overall[code] = round(rate, 3)
        other_rate = other_median(ctx, "overall_e", f"{code}_rate")
        if other_rate is not None:
            overall[f"{code}_other_median"] = round(other_rate, 3)
            if other_rate > 0:
                overall[f"{code}_ratio"] = round(rate / other_rate, 2)
    evidence["overall"] = overall
    for cls in SIZES:
        group = [b for b in lot if b["label"] == cls]
        if not group:
            continue
        key = cls.lower()
        evidence[f"e_rates_{key}"] = {
            code: round(sum(bool(fn(b, ctx)) for b in group) / len(group), 3)
            for code, fn in rules
        }
    return {"flag": False, "type": "L-NONE", "evidence": evidence}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    loaded = {}
    summaries = {}
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes, lot_name=name)
        loaded[name] = (boxes, ctx)
        summaries[name] = lot_summary(boxes, ctx)

    report, flags, table = [], [], []
    for name, (boxes, ctx) in loaded.items():
        ctx.other_summaries = {k: v for k, v in summaries.items() if k != name}
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries = []
        all_evidence = {}
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            all_evidence[rule_name] = result.get("evidence", {})
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": all_evidence}])
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
