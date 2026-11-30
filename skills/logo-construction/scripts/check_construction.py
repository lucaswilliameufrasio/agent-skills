#!/usr/bin/env python3
"""Check a logo construction claim against measurements.

Formulas and system names live in references/construction.md.
Numeric thresholds live in references/tolerances.json.
This script is the lock: a story that fails here leaves the explanation.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOLERANCE_PATH = ROOT / "references" / "tolerances.json"
PHI = (1.0 + math.sqrt(5.0)) / 2.0

REQUIRED_TOLERANCES = (
    "phi_relative",
    "construction_relative",
    "fibonacci_relative",
    "same_line_relative",
    "overshoot_default_min",
    "overshoot_default_max",
)

NAMED_RATIOS = {
    "phi": PHI,
    "sqrt2": math.sqrt(2.0),
    "sqrt3": math.sqrt(3.0),
    "sqrt5": math.sqrt(5.0),
    "half": 0.5,
    "third": 1.0 / 3.0,
    "quarter": 0.25,
}


def load_tolerances():
    data = json.loads(TOLERANCE_PATH.read_text(encoding="utf-8"))
    missing = [key for key in REQUIRED_TOLERANCES if key not in data]
    if missing:
        raise SystemExit(f"tolerances.json lacks {', '.join(missing)}")
    return data


TOL = load_tolerances()


def fmt(value):
    return f"{float(value):.6g}"


def close(left, right, relative):
    scale = max(abs(left), abs(right), 1e-12)
    return abs(left - right) <= relative * scale


def local_name(tag):
    if tag.startswith("{"):
        return tag.split("}", 1)[1]
    return tag


def as_float(value, label):
    if isinstance(value, bool) or value is None:
        raise ValueError(f"{label} is missing")
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip()
    if text.endswith("%") or text.endswith("px") or text.endswith("mm"):
        raise ValueError(f"{label} uses a unit; use user units")
    return float(text)


def fibonacci_window(length):
    series = [1, 1]
    while len(series) < length + 40:
        series.append(series[-1] + series[-2])
    windows = []
    start = 0
    while start + length <= len(series):
        windows.append(series[start:start + length])
        start = start + 1
    return windows


def is_scaled_fibonacci(radii, relative):
    values = sorted(float(radius) for radius in radii)
    if len(values) < 2:
        return False
    if len(values) == 2 and close(values[0], values[1], relative):
        return False
    for window in fibonacci_window(len(values)):
        scale = values[0] / window[0]
        matched = True
        for got, base in zip(values, window):
            if not close(got, base * scale, relative):
                matched = False
                break
        if matched:
            return True
    return False


def entity_refusal(svg_text):
    folded = svg_text.lower()
    if "<!doctype" in folded or "<!entity" in folded:
        return "SVG declares a DOCTYPE or ENTITY; expansion is refused"
    return None


def parse_svg(svg_text):
    problems = []
    flags = {
        "viewbox": False,
        "text": False,
        "image": False,
        "use": False,
        "foreign": False,
    }
    refused = entity_refusal(svg_text)
    if refused:
        return {}, [refused], flags
    try:
        root = ET.fromstring(svg_text)
    except ET.ParseError as exc:
        return {}, [f"SVG did not parse: {exc}"], flags

    if local_name(root.tag) != "svg":
        problems.append("root element is not svg")
    if root.get("viewBox"):
        flags["viewbox"] = True
    if root.get("transform"):
        problems.append("expand transforms before checking")

    shapes = {}
    for element in root.iter():
        name = local_name(element.tag)
        if name in {"text", "tspan", "textPath"}:
            flags["text"] = True
        if name == "image":
            flags["image"] = True
        if name == "use":
            flags["use"] = True
        if name == "foreignObject":
            flags["foreign"] = True
        if element.get("transform") and element is not root:
            problems.append("expand transforms before checking")
        ident = element.get("id")
        if not ident:
            continue
        if ident in shapes:
            problems.append(f"duplicate id {ident}")
            continue
        shape = shape_from(element, name)
        if shape is not None:
            shapes[ident] = shape
    return shapes, problems, flags


def shape_from(element, name):
    try:
        if name == "circle":
            return {
                "kind": "circle",
                "cx": as_float(element.get("cx", "0"), "cx"),
                "cy": as_float(element.get("cy", "0"), "cy"),
                "r": as_float(element.get("r"), "r"),
            }
        if name == "ellipse":
            return {
                "kind": "ellipse",
                "cx": as_float(element.get("cx", "0"), "cx"),
                "cy": as_float(element.get("cy", "0"), "cy"),
                "rx": as_float(element.get("rx"), "rx"),
                "ry": as_float(element.get("ry"), "ry"),
            }
        if name == "rect":
            return {
                "kind": "rect",
                "x": as_float(element.get("x", "0"), "x"),
                "y": as_float(element.get("y", "0"), "y"),
                "width": as_float(element.get("width"), "width"),
                "height": as_float(element.get("height"), "height"),
            }
    except ValueError as exc:
        return {"kind": "invalid", "error": str(exc)}
    return None


def extent_of(shape, axis):
    if shape["kind"] == "circle":
        size = 2.0 * shape["r"]
        center = shape["cy"] if axis == "y" else shape["cx"]
        return size, center
    if shape["kind"] == "ellipse":
        if axis == "y":
            return 2.0 * shape["ry"], shape["cy"]
        return 2.0 * shape["rx"], shape["cx"]
    if shape["kind"] == "rect":
        if axis == "y":
            return shape["height"], shape["y"] + shape["height"] / 2.0
        return shape["width"], shape["x"] + shape["width"] / 2.0
    raise ValueError(f"cannot measure a {shape['kind']}")


def resolve_extent(spec, shapes, axis):
    if isinstance(spec, str):
        if spec not in shapes:
            raise KeyError(spec)
        shape = shapes[spec]
        if shape["kind"] == "invalid":
            raise ValueError(shape["error"])
        return extent_of(shape, axis)
    return as_float(spec["size"], "size"), as_float(spec["center"], "center")


def expect_ratio(expect):
    if isinstance(expect, str):
        if expect not in NAMED_RATIOS:
            raise KeyError(expect)
        return NAMED_RATIOS[expect], expect == "phi"
    return as_float(expect, "expect"), False


def check_ratio(item):
    target, is_phi = expect_ratio(item["expect"])
    left = as_float(item["left"], "left") if not isinstance(item["left"], dict) else None
    right = as_float(item["right"], "right") if not isinstance(item["right"], dict) else None
    if isinstance(item["left"], dict) or isinstance(item["right"], dict):
        raise ValueError("element ratio claims are resolved by the caller")
    if right == 0:
        return "ratio denominator is 0"
    measured = left / right
    relative = TOL["phi_relative"] if is_phi else TOL["construction_relative"]
    if close(measured, target, relative):
        return None
    return f"ratio {fmt(measured)} does not match {item['expect']} ({fmt(target)})"


def resolve_number(spec, shapes, axis):
    if isinstance(spec, dict):
        if "id" in spec:
            size, _center = resolve_extent(spec["id"], shapes, spec.get("axis", axis))
            return size
        return as_float(spec["size"], "size")
    return as_float(spec, "ratio side")


def check_claims(claim, shapes):
    problems = []
    notes = []
    items = claim.get("claims")
    if not isinstance(items, list) or not items:
        problems.append("claims must be a non-empty list")
        return problems, notes
    for index, item in enumerate(items):
        if not isinstance(item, dict) or "kind" not in item:
            problems.append(f"claim {index} lacks kind")
            continue
        try:
            message, note = dispatch_claim(item, shapes)
        except (KeyError, ValueError, TypeError) as exc:
            message = f"claim {index} ({item.get('kind')}): {exc}"
            note = None
        if message:
            problems.append(message)
        elif note:
            notes.append(note)
    return problems, notes


def dispatch_claim(item, shapes):
    kind = item["kind"]
    if kind == "freehand":
        reason = str(item.get("reason", "")).strip()
        if not reason:
            return "freehand needs a reason", None
        return None, f"freehand: {reason}"
    if kind == "ratio":
        return check_ratio_item(item, shapes)
    if kind == "fibonacci_radii":
        return check_fibonacci(item, shapes)
    if kind == "golden_spiral":
        return check_golden_spiral(item)
    if kind == "vesica":
        return check_vesica(item, shapes)
    if kind == "tangent_circles":
        return check_tangent_circles(item, shapes)
    if kind == "tangent_vectors":
        return check_tangent_vectors(item)
    if kind == "superellipse":
        return check_superellipse(item)
    if kind == "pentagon_diagonal":
        return check_pentagon(item)
    if kind == "root_rectangle":
        return check_root_rectangle(item)
    if kind == "rotation":
        return check_rotation(item)
    return f"unknown claim kind {kind}", None


def check_ratio_item(item, shapes):
    axis = item.get("axis", "y")
    left = resolve_number(item["left"], shapes, axis)
    right = resolve_number(item["right"], shapes, axis)
    message = check_ratio({"left": left, "right": right, "expect": item["expect"]})
    if message:
        return message, None
    return None, f"ratio matches {item['expect']}"


def circle_radii(item, shapes):
    if "radii" in item:
        return [as_float(radius, "radius") for radius in item["radii"]]
    radii = []
    for ident in item["ids"]:
        shape = shapes[ident]
        if shape["kind"] != "circle":
            raise ValueError(f"{ident} is not a circle")
        radii.append(shape["r"])
    return radii


def check_fibonacci(item, shapes):
    radii = circle_radii(item, shapes)
    if is_scaled_fibonacci(radii, TOL["fibonacci_relative"]):
        listed = ", ".join(fmt(radius) for radius in radii)
        return None, f"fibonacci radii {listed}"
    listed = ", ".join(fmt(radius) for radius in radii)
    return f"radii {listed} are not a scaled Fibonacci run", None


def check_golden_spiral(item):
    start = as_float(item["start"], "start")
    samples = item["samples"]
    if not samples:
        return "golden spiral needs samples", None
    relative = TOL["construction_relative"]
    for index, sample in enumerate(samples):
        theta = as_float(sample["theta"], "theta")
        radius = as_float(sample["radius"], "radius")
        expected = start * PHI ** (2.0 * theta / math.pi)
        if not close(radius, expected, relative):
            return (
                f"golden spiral sample {index} is {fmt(radius)}; "
                f"r(theta) at {fmt(theta)} rad is {fmt(expected)}. theta is radians"
            ), None
    return None, "golden spiral samples match r(theta) = a * phi ** (2 * theta / pi)"


def circle_pair(item, shapes):
    left = shapes[item["a"]]
    right = shapes[item["b"]]
    if left["kind"] != "circle" or right["kind"] != "circle":
        raise ValueError("both shapes must be circles")
    if left["kind"] == "invalid" or right["kind"] == "invalid":
        raise ValueError("circle has an unreadable attribute")
    distance = math.hypot(right["cx"] - left["cx"], right["cy"] - left["cy"])
    return left, right, distance


def check_vesica(item, shapes):
    left, right, distance = circle_pair(item, shapes)
    relative = TOL["construction_relative"]
    if not close(left["r"], right["r"], relative):
        return "vesica radii differ", None
    if not close(distance, left["r"], relative):
        return (
            f"vesica center distance is {fmt(distance)}; radius is {fmt(left['r'])}"
        ), None
    height = 2.0 * math.sqrt(max(left["r"] ** 2 - (distance / 2.0) ** 2, 0.0))
    expected = left["r"] * math.sqrt(3.0)
    if not close(height, expected, relative):
        return f"vesica height is {fmt(height)}; r * sqrt(3) is {fmt(expected)}", None
    return None, f"vesica height {fmt(height)} matches r * sqrt(3)"


def check_tangent_circles(item, shapes):
    left, right, distance = circle_pair(item, shapes)
    mode = item.get("mode", "external")
    if mode == "external":
        target = left["r"] + right["r"]
    elif mode == "internal":
        target = abs(left["r"] - right["r"])
    else:
        return f"unknown tangent mode {mode}", None
    if not close(distance, target, TOL["construction_relative"]):
        return (
            f"{mode} tangent distance is {fmt(distance)}; expected {fmt(target)}"
        ), None
    return None, f"{mode} tangent"


def check_tangent_vectors(item):
    a_x, a_y = item["a"]
    b_x, b_y = item["b"]
    a_x = as_float(a_x, "vector")
    a_y = as_float(a_y, "vector")
    b_x = as_float(b_x, "vector")
    b_y = as_float(b_y, "vector")
    scale = math.hypot(a_x, a_y) * math.hypot(b_x, b_y)
    if scale == 0:
        return "tangent vector has length 0", None
    cross = a_x * b_y - a_y * b_x
    dot = a_x * b_x + a_y * b_y
    if abs(cross) / scale > TOL["construction_relative"]:
        return "curve ends are not tangent (G1)", None
    if dot <= 0:
        return "tangent directions oppose each other", None
    return None, "G1 tangent"


def check_superellipse(item):
    width = as_float(item["a"], "a")
    height = as_float(item["b"], "b")
    power = as_float(item["n"], "n")
    if width <= 0 or height <= 0 or power <= 0:
        return "superellipse a, b, and n must be positive", None
    relative = TOL["construction_relative"]
    for index, point in enumerate(item["points"]):
        x_value = as_float(point[0], "x")
        y_value = as_float(point[1], "y")
        value = abs(x_value / width) ** power + abs(y_value / height) ** power
        if not close(value, 1.0, relative):
            return f"superellipse point {index} measures {fmt(value)}; expected 1", None
    return None, f"superellipse n={fmt(power)}"


def check_pentagon(item):
    side = as_float(item["side"], "side")
    diagonal = as_float(item["diagonal"], "diagonal")
    expected = side * PHI
    if not close(diagonal, expected, TOL["phi_relative"]):
        return (
            f"pentagon diagonal {fmt(diagonal)} does not match side * phi ({fmt(expected)})"
        ), None
    return None, "pentagon diagonal matches phi"


def check_root_rectangle(item):
    width = as_float(item["width"], "width")
    height = as_float(item["height"], "height")
    root = int(item["root"])
    if root not in {2, 3, 5}:
        return "root rectangle uses root 2, 3, or 5", None
    short = min(width, height)
    long = max(width, height)
    expected = short * math.sqrt(root)
    if not close(long, expected, TOL["construction_relative"]):
        return (
            f"root-{root} long side is {fmt(long)}; expected {fmt(expected)}"
        ), None
    return None, f"root-{root} rectangle"


def check_rotation(item):
    center_x = as_float(item["cx"], "cx")
    center_y = as_float(item["cy"], "cy")
    order = int(item["order"])
    if order < 2:
        return "rotation order must be at least 2", None
    points = [(as_float(point[0], "x"), as_float(point[1], "y")) for point in item["points"]]
    if len(points) < order:
        return "rotation needs one point per step", None
    step = 2.0 * math.pi / order
    relative = TOL["construction_relative"]
    for point in points:
        for turn in range(1, order):
            angle = step * turn
            dx = point[0] - center_x
            dy = point[1] - center_y
            rotated = (
                center_x + dx * math.cos(angle) - dy * math.sin(angle),
                center_y + dx * math.sin(angle) + dy * math.cos(angle),
            )
            if not matches_point(rotated, points, (center_x, center_y), relative):
                return f"rotation of order {order} misses a point", None
    return None, f"rotation of order {order}"


def matches_point(candidate, points, center, relative):
    span = math.hypot(candidate[0] - center[0], candidate[1] - center[1])
    span = max(span, 1e-9)
    for point in points:
        if math.hypot(candidate[0] - point[0], candidate[1] - point[1]) <= relative * span:
            return True
    return False


def check_structure(claim, flags):
    problems = []
    require_viewbox = claim.get("require_viewbox", True)
    forbid_text = claim.get("forbid_text", True)
    forbid_images = claim.get("forbid_images", True)
    if require_viewbox and not flags["viewbox"]:
        problems.append("svg lacks a viewBox")
    if forbid_text and flags["text"]:
        problems.append("text is still live; outline the letters before the master is final")
    if forbid_images and flags["image"]:
        problems.append("the master contains an embedded raster")
    if flags["use"]:
        problems.append("expand use elements before checking")
    if flags["foreign"]:
        problems.append("remove foreignObject before checking")
    if not isinstance(claim.get("exact_grid"), bool):
        problems.append("exact_grid must be true or false")
    return problems


def check_alignments(claim, shapes):
    problems = []
    warnings = []
    alignments = claim.get("alignments", [])
    optical = claim.get("optical", [])
    if not isinstance(alignments, list) or not isinstance(optical, list):
        return ["alignments and optical must be lists"], []
    exact = claim.get("exact_grid")
    if exact is True and alignments:
        problems.append(
            "exact_grid is true while an alignment is filed; an alignment is an optical correction"
        )
        return problems, warnings
    for index, pair in enumerate(alignments):
        message, warning = check_one_alignment(pair, index, shapes, optical)
        if message:
            problems.append(message)
        if warning:
            warnings.append(warning)
    return problems, warnings


def check_one_alignment(pair, index, shapes, optical):
    ident = pair.get("id")
    axis = pair.get("axis", "y")
    try:
        curve_size, curve_center = resolve_extent(pair["curve"], shapes, axis)
        flat_size, flat_center = resolve_extent(pair["flat"], shapes, axis)
    except (KeyError, ValueError, TypeError) as exc:
        return f"alignment {index}: {exc}", None
    if flat_size == 0:
        return f"alignment {index}: the flat extent is 0", None
    if not close(curve_center, flat_center, TOL["construction_relative"]):
        return f"alignment {ident or index}: centers do not share an axis", None
    amount = (curve_size - flat_size) / flat_size
    if amount <= TOL["same_line_relative"]:
        return (
            f"alignment {ident or index}: the curve is not larger than the flat "
            f"(measured {fmt(amount)})"
        ), None
    note = None
    for candidate in optical:
        if candidate.get("id") == ident:
            note = candidate
            break
    if note is None:
        return f"alignment {ident or index}: file an optical note with the measured amount", None
    reason = str(note.get("reason", "")).strip()
    if not reason:
        return f"alignment {ident}: the optical note needs a reason naming the size you looked at", None
    try:
        stated = as_float(note.get("amount"), "amount")
    except ValueError as exc:
        return f"alignment {ident}: {exc}", None
    if not close(stated, amount, TOL["construction_relative"]):
        return (
            f"alignment {ident}: note says {fmt(stated)}; drawing measures {fmt(amount)}"
        ), None
    warning = None
    if amount < TOL["overshoot_default_min"] or amount > TOL["overshoot_default_max"]:
        warning = (
            f"alignment {ident}: overshoot {fmt(amount)} is outside the default band; "
            "the note matches the drawing"
        )
    return None, warning


def evaluate(svg_text, claim):
    if not isinstance(claim, dict):
        return ["claim must be a JSON object"], [], []
    shapes, parse_problems, flags = parse_svg(svg_text)
    stopped = ("SVG did not parse", "SVG declares a DOCTYPE")
    if any(problem.startswith(stopped) for problem in parse_problems):
        return parse_problems, [], []
    problems = list(parse_problems)
    problems.extend(check_structure(claim, flags))
    align_problems, warnings = check_alignments(claim, shapes)
    problems.extend(align_problems)
    claim_problems, notes = check_claims(claim, shapes)
    problems.extend(claim_problems)
    return problems, warnings, notes


def blank_svg(*bodies):
    inner = "\n".join(bodies)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">\n'
        f"{inner}\n</svg>"
    )


def base_claim(claims, exact_grid=True, alignments=None, optical=None):
    return {
        "exact_grid": exact_grid,
        "optical": [] if optical is None else optical,
        "alignments": [] if alignments is None else alignments,
        "claims": claims,
    }


def run_self_test():
    failures = 0

    def check(name, svg, claim, should_pass):
        nonlocal failures
        problems, _warnings, _notes = evaluate(svg, claim)
        passed = len(problems) == 0
        if passed == should_pass:
            print(f"pass  {name}")
            return
        failures += 1
        print(f"FAIL  {name}")
        if problems:
            for problem in problems:
                print(f"      {problem}")
        else:
            print("      expected a failure and the claim passed")

    def check_warning(name, svg, claim):
        nonlocal failures
        problems, warnings, _notes = evaluate(svg, claim)
        if problems or not warnings:
            failures += 1
            print(f"FAIL  {name}")
            for problem in problems:
                print(f"      {problem}")
            if not warnings:
                print("      expected a warning")
            return
        print(f"pass  {name}")

    phi_gap = abs((13.0 / 8.0) - PHI) / PHI
    if phi_gap <= TOL["phi_relative"]:
        failures += 1
        print("FAIL  phi tolerance still rejects 13/8")
    else:
        print("pass  phi tolerance rejects 13/8")

    empty = blank_svg()
    check(
        "phi exact",
        empty,
        base_claim([{"kind": "ratio", "left": PHI, "right": 1, "expect": "phi"}]),
        True,
    )
    check(
        "phi rejects 13/8",
        empty,
        base_claim([{"kind": "ratio", "left": 13, "right": 8, "expect": "phi"}]),
        False,
    )
    check(
        "phi rejects 8/5",
        empty,
        base_claim([{"kind": "ratio", "left": 8, "right": 5, "expect": "phi"}]),
        False,
    )
    check(
        "phi rejects 50/30",
        empty,
        base_claim([{"kind": "ratio", "left": 50, "right": 30, "expect": "phi"}]),
        False,
    )
    check(
        "fibonacci 8,13,21",
        empty,
        base_claim([{"kind": "fibonacci_radii", "radii": [8, 13, 21]}]),
        True,
    )
    check(
        "fibonacci scaled 10,20,30,50",
        empty,
        base_claim([{"kind": "fibonacci_radii", "radii": [10, 20, 30, 50]}]),
        True,
    )
    check(
        "fibonacci rejects 10,20,30,40",
        empty,
        base_claim([{"kind": "fibonacci_radii", "radii": [10, 20, 30, 40]}]),
        False,
    )
    check(
        "fibonacci rejects a doubled pair dressed up as a run of two equals",
        empty,
        base_claim([{"kind": "fibonacci_radii", "radii": [40, 40]}]),
        False,
    )
    check(
        "fibonacci 1,1,2 scaled",
        empty,
        base_claim([{"kind": "fibonacci_radii", "radii": [8, 8, 16]}]),
        True,
    )
    check(
        "powers of two are not Fibonacci",
        empty,
        base_claim([{"kind": "fibonacci_radii", "radii": [1, 2, 4]}]),
        False,
    )

    spiral = []
    turn = 0
    while turn < 4:
        theta = turn * math.pi / 2.0
        spiral.append({"theta": theta, "radius": 10.0 * PHI ** (2.0 * theta / math.pi)})
        turn = turn + 1
    check(
        "golden spiral quarter turns",
        empty,
        base_claim([{"kind": "golden_spiral", "start": 10, "samples": spiral}]),
        True,
    )
    quarter_circle = []
    radii = [1, 1, 2, 3]
    for index, radius in enumerate(radii):
        quarter_circle.append({"theta": index * math.pi / 2.0, "radius": radius})
    check(
        "Fibonacci quarter-circles are not the golden spiral",
        empty,
        base_claim([{"kind": "golden_spiral", "start": 1, "samples": quarter_circle}]),
        False,
    )

    check(
        "harmonic 6:4:3",
        empty,
        base_claim([
            {"kind": "ratio", "left": 6, "right": 12, "expect": "half"},
            {"kind": "ratio", "left": 4, "right": 12, "expect": "third"},
            {"kind": "ratio", "left": 3, "right": 12, "expect": "quarter"},
        ]),
        True,
    )
    check(
        "root-5 frame is not phi",
        empty,
        base_claim([
            {"kind": "ratio", "left": math.sqrt(5.0), "right": 1, "expect": "phi"}
        ]),
        False,
    )
    check(
        "root-5 rectangle",
        empty,
        base_claim([
            {"kind": "root_rectangle", "width": 100, "height": 100 * math.sqrt(5.0), "root": 5}
        ]),
        True,
    )
    check(
        "root-2 rectangle",
        empty,
        base_claim([
            {"kind": "root_rectangle", "width": 100, "height": 100 * math.sqrt(2.0), "root": 2}
        ]),
        True,
    )
    frame = blank_svg(
        f'<rect id="frame" x="0" y="0" width="100" height="{100 * math.sqrt(2.0)}"/>'
    )
    check(
        "element ratio reads the rect",
        frame,
        base_claim([{
            "kind": "ratio",
            "left": {"id": "frame", "axis": "y"},
            "right": {"id": "frame", "axis": "x"},
            "expect": "sqrt2",
        }]),
        True,
    )
    check(
        "pentagon diagonal",
        empty,
        base_claim([{"kind": "pentagon_diagonal", "side": 10, "diagonal": 10 * PHI}]),
        True,
    )

    squircle = (0.5) ** 0.25
    check(
        "superellipse n=4",
        empty,
        base_claim([
            {"kind": "superellipse", "a": 1, "b": 1, "n": 4, "points": [[squircle, squircle]]}
        ]),
        True,
    )
    circle_point = math.sqrt(2.0) / 2.0
    check(
        "a circle point is not on the n=4 squircle",
        empty,
        base_claim([
            {
                "kind": "superellipse",
                "a": 1,
                "b": 1,
                "n": 4,
                "points": [[circle_point, circle_point]],
            }
        ]),
        False,
    )

    hexagon = []
    for step in range(6):
        angle = step * math.pi / 3.0
        hexagon.append([math.cos(angle), math.sin(angle)])
    check(
        "rotation of order 6",
        empty,
        base_claim([
            {"kind": "rotation", "cx": 0, "cy": 0, "order": 6, "points": hexagon}
        ]),
        True,
    )
    check(
        "G1 same direction",
        empty,
        base_claim([{"kind": "tangent_vectors", "a": [1, 0], "b": [2, 0]}]),
        True,
    )
    check(
        "G1 rejects a corner",
        empty,
        base_claim([{"kind": "tangent_vectors", "a": [1, 0], "b": [0, 1]}]),
        False,
    )
    check(
        "G1 rejects an opposing direction",
        empty,
        base_claim([{"kind": "tangent_vectors", "a": [1, 0], "b": [-1, 0]}]),
        False,
    )

    tangent_svg = blank_svg(
        '<circle id="hull" cx="40" cy="100" r="30"/>',
        '<circle id="sun" cx="90" cy="100" r="20"/>',
    )
    check(
        "external tangent circles",
        tangent_svg,
        base_claim([
            {"kind": "tangent_circles", "a": "hull", "b": "sun", "mode": "external"}
        ]),
        True,
    )

    aligned = blank_svg(
        '<rect id="cap" x="10" y="50" width="40" height="100"/>',
        '<circle id="sun" cx="80" cy="100" r="50"/>',
    )
    check(
        "mathematical alignment of curve and flat fails",
        aligned,
        base_claim(
            [{"kind": "freehand", "reason": "circle and bar share a cap line"}],
            exact_grid=False,
            alignments=[{"id": "sun", "curve": "sun", "flat": "cap"}],
        ),
        False,
    )
    overshoot = blank_svg(
        '<rect id="cap" x="10" y="50" width="40" height="100"/>',
        '<circle id="sun" cx="80" cy="100" r="51"/>',
    )
    check(
        "declared 2 percent overshoot",
        overshoot,
        base_claim(
            [{"kind": "freehand", "reason": "sun is optically larger than the cap"}],
            exact_grid=False,
            alignments=[{"id": "sun", "curve": "sun", "flat": "cap"}],
            optical=[{
                "id": "sun",
                "amount": (102.0 - 100.0) / 100.0,
                "reason": "looked at 24px",
            }],
        ),
        True,
    )
    check(
        "exact_grid cannot carry an alignment",
        overshoot,
        base_claim(
            [{"kind": "freehand", "reason": "grid claimed exact"}],
            exact_grid=True,
            alignments=[{"id": "sun", "curve": "sun", "flat": "cap"}],
            optical=[{
                "id": "sun",
                "amount": 0.02,
                "reason": "looked at 24px",
            }],
        ),
        False,
    )
    large = blank_svg(
        '<rect id="cap" x="10" y="50" width="40" height="100"/>',
        '<circle id="sun" cx="80" cy="100" r="54"/>',
    )
    check_warning(
        "overshoot outside the default band warns and still passes when declared",
        large,
        base_claim(
            [{"kind": "freehand", "reason": "large overshoot kept after a look"}],
            exact_grid=False,
            alignments=[{"id": "sun", "curve": "sun", "flat": "cap"}],
            optical=[{
                "id": "sun",
                "amount": (108.0 - 100.0) / 100.0,
                "reason": "looked at 16px",
            }],
        ),
    )

    live_text = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10">'
        "<text>Silt</text></svg>"
    )
    check(
        "live text fails the master",
        live_text,
        base_claim([{"kind": "freehand", "reason": "letters not outlined"}]),
        False,
    )

    unrelated = blank_svg('<rect id="box" x="0" y="0" width="40" height="10"/>')
    check(
        "typed golden spiral is not read from the drawing",
        unrelated,
        base_claim([{
            "kind": "golden_spiral",
            "start": 10,
            "samples": [{"theta": 0, "radius": 10}],
        }]),
        True,
    )

    bomb = (
        '<?xml version="1.0"?>\n'
        "<!DOCTYPE svg [\n"
        '<!ENTITY a "AAAAAAAAAA">\n'
        '<!ENTITY b "&a;&a;&a;&a;&a;&a;&a;&a;&a;&a;">\n'
        "]>\n"
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10">&b;</svg>'
    )
    bomb_problems, _bomb_warnings, _bomb_notes = evaluate(
        bomb,
        base_claim([{"kind": "freehand", "reason": "entity bomb"}]),
    )
    if bomb_problems == ["SVG declares a DOCTYPE or ENTITY; expansion is refused"]:
        print("pass  entity expansion is refused")
    else:
        failures += 1
        print("FAIL  entity expansion is refused")
        for problem in bomb_problems:
            print(f"      {problem}")

    fixture_svg = (ROOT / "fixtures" / "vesica.svg").read_text(encoding="utf-8")
    fixture_claim = json.loads((ROOT / "fixtures" / "vesica.json").read_text(encoding="utf-8"))
    check("fixture vesica", fixture_svg, fixture_claim, True)

    if failures:
        print(f"self-test: {failures} failed")
    else:
        print("self-test: all passed")
    return failures


def print_report(problems, warnings, notes):
    for note in notes:
        print(f"pass  {note}")
    for warning in warnings:
        print(f"warning  {warning}")
    for problem in problems:
        print(f"fail  {problem}")
    if not problems and not notes:
        print("pass  no claim notes")


def main(argv):
    parser = argparse.ArgumentParser(
        description=(
            "Measure a logo claim. Thresholds: references/tolerances.json. "
            "Systems: references/construction.md. "
            "exact_grid is required. require_viewbox, forbid_text, and "
            "forbid_images default to true. theta in golden_spiral is radians. "
            "A cubic end direction is (P1 - P0); the other end is (P3 - P2)."
        )
    )
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("svg", nargs="?")
    parser.add_argument("claim", nargs="?")
    args = parser.parse_args(argv)
    if args.self_test:
        return 1 if run_self_test() else 0
    if not args.svg or not args.claim:
        parser.error("give mark.svg and claim.json, or pass --self-test")
    svg_text = Path(args.svg).read_text(encoding="utf-8")
    claim = json.loads(Path(args.claim).read_text(encoding="utf-8"))
    problems, warnings, notes = evaluate(svg_text, claim)
    print_report(problems, warnings, notes)
    if problems:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
