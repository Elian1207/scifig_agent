from __future__ import annotations

from typing import Any, Dict, List


class FigureSpecError(ValueError):
    pass


def _require(obj: Dict[str, Any], key: str, where: str) -> Any:
    if key not in obj:
        raise FigureSpecError(f"Missing required key `{key}` in {where}.")
    return obj[key]


def _check_rgb(value: Any, where: str) -> None:
    if not isinstance(value, list) or len(value) != 3:
        raise FigureSpecError(f"{where} must be an RGB list.")
    for n in value:
        if not isinstance(n, int) or not 0 <= n <= 255:
            raise FigureSpecError(f"{where} contains invalid RGB value: {value}.")


def _check_numeric(v: Any, where: str) -> None:
    if not isinstance(v, (int, float)):
        raise FigureSpecError(f"{where} must be numeric.")


def _check_box_inside_canvas(element: Dict[str, Any], canvas: Dict[str, Any], where: str) -> None:
    x = element.get("x")
    y = element.get("y")
    w = element.get("width")
    h = element.get("height")
    if not all(isinstance(v, (int, float)) for v in [x, y, w, h]):
        raise FigureSpecError(f"{where} must define numeric x, y, width, height.")
    if w <= 0 or h <= 0:
        raise FigureSpecError(f"{where} width and height must be positive.")
    if x < 0 or y < 0 or x + w > canvas["width_pt"] or y - h < 0:
        raise FigureSpecError(
            f"{where} is outside canvas. "
            f"box=(x={x}, y={y}, w={w}, h={h}), canvas=({canvas['width_pt']} x {canvas['height_pt']})"
        )


def validate_spec(spec: Dict[str, Any]) -> List[str]:
    warnings: List[str] = []

    canvas = _require(spec, "canvas", "root")
    style = _require(spec, "style", "root")
    materials = _require(spec, "materials", "root")
    elements = _require(spec, "elements", "root")

    _check_numeric(_require(canvas, "width_pt", "canvas"), "canvas.width_pt")
    _check_numeric(_require(canvas, "height_pt", "canvas"), "canvas.height_pt")
    _check_rgb(_require(canvas, "background_rgb", "canvas"), "canvas.background_rgb")

    _require(style, "font_postscript_name", "style")
    _check_numeric(_require(style, "default_font_size_pt", "style"), "style.default_font_size_pt")
    _check_numeric(_require(style, "small_font_size_pt", "style"), "style.small_font_size_pt")
    _check_numeric(_require(style, "default_stroke_width_pt", "style"), "style.default_stroke_width_pt")

    allowed_materials = set(spec.get("checks", {}).get("allowed_materials", []))
    supported_types = set(spec.get("checks", {}).get("supported_element_types", []))

    if not allowed_materials:
        allowed_materials = set(materials.keys())
    if not supported_types:
        supported_types = {"rounded_rect", "bridge_array", "text", "line", "arrow"}

    for mat_name, mat in materials.items():
        if mat_name not in allowed_materials:
            raise FigureSpecError(f"Unknown material `{mat_name}`.")
        _check_rgb(_require(mat, "fill_rgb", f"materials.{mat_name}"), f"materials.{mat_name}.fill_rgb")
        _check_rgb(_require(mat, "stroke_rgb", f"materials.{mat_name}"), f"materials.{mat_name}.stroke_rgb")

    if not isinstance(elements, list) or len(elements) == 0:
        raise FigureSpecError("elements must be a non-empty list.")

    seen_ids = set()
    for idx, el in enumerate(elements):
        where = f"elements[{idx}]"
        el_id = _require(el, "id", where)
        if el_id in seen_ids:
            raise FigureSpecError(f"Duplicate element id: `{el_id}`.")
        seen_ids.add(el_id)

        el_type = _require(el, "type", where)
        if el_type not in supported_types:
            raise FigureSpecError(f"Unsupported element type `{el_type}` in {where}.")

        _require(el, "layer", where)

        if el_type == "rounded_rect":
            mat = _require(el, "material", where)
            if mat not in materials:
                raise FigureSpecError(f"{where}.material `{mat}` is not defined.")
            _check_box_inside_canvas(el, canvas, where)
            _check_numeric(_require(el, "corner_radius", where), f"{where}.corner_radius")

        elif el_type == "bridge_array":
            mat = _require(el, "material", where)
            if mat not in materials:
                raise FigureSpecError(f"{where}.material `{mat}` is not defined.")
            for k in ["start_x", "end_x", "center_y", "height", "spacing_y"]:
                _check_numeric(_require(el, k, where), f"{where}.{k}")
            count = _require(el, "count", where)
            if not isinstance(count, int) or count <= 0:
                raise FigureSpecError(f"{where}.count must be a positive integer.")
            if el["start_x"] >= el["end_x"]:
                raise FigureSpecError(f"{where}.start_x must be smaller than end_x.")
            if count > 9:
                warnings.append(f"{where}.count is high; labels may become crowded.")

        elif el_type == "text":
            _require(el, "text", where)
            _check_numeric(_require(el, "x", where), f"{where}.x")
            _check_numeric(_require(el, "y", where), f"{where}.y")
            _check_numeric(_require(el, "size_pt", where), f"{where}.size_pt")
            _check_rgb(_require(el, "color_rgb", where), f"{where}.color_rgb")

        elif el_type in ("line", "arrow"):
            for k in ["x1", "y1", "x2", "y2", "stroke_width_pt"]:
                _check_numeric(_require(el, k, where), f"{where}.{k}")
            _check_rgb(_require(el, "stroke_rgb", where), f"{where}.stroke_rgb")

        label = el.get("label")
        if label is not None:
            if not isinstance(label, dict):
                raise FigureSpecError(f"{where}.label must be an object.")
            _require(label, "text", f"{where}.label")
            _check_numeric(_require(label, "x", f"{where}.label"), f"{where}.label.x")
            _check_numeric(_require(label, "y", f"{where}.label"), f"{where}.label.y")
            _check_numeric(_require(label, "size_pt", f"{where}.label"), f"{where}.label.size_pt")
            _check_rgb(_require(label, "color_rgb", f"{where}.label"), f"{where}.label.color_rgb")
            _require(label, "layer", f"{where}.label")

    return warnings
