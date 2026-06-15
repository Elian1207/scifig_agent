from __future__ import annotations

from typing import Any, Dict, List
import json
import re


def rgb_js(rgb: List[int]) -> str:
    return f"rgb({rgb[0]}, {rgb[1]}, {rgb[2]})"


def js_string(s: str) -> str:
    return json.dumps(s, ensure_ascii=True)


def safe_ascii_comment(s: str) -> str:
    return re.sub(r"[^\x00-\x7F]+", "-", s)


def render_jsx(spec: Dict[str, Any]) -> str:
    canvas = spec["canvas"]
    style = spec["style"]
    materials = spec["materials"]
    elements = spec["elements"]

    font_name = style.get("font_postscript_name", "ArialMT")
    default_font_size = style.get("default_font_size_pt", 24)
    default_stroke_width = style.get("default_stroke_width_pt", 2)
    figure_id = safe_ascii_comment(spec.get("figure_id", "figure"))

    layer_names = []
    for el in elements:
        if el["layer"] not in layer_names:
            layer_names.append(el["layer"])
        label = el.get("label")
        if label and label["layer"] not in layer_names:
            layer_names.append(label["layer"])

    layer_init_js = []
    for name in layer_names:
        var_name = "layer_" + re.sub(r"[^A-Za-z0-9_]", "_", name)
        layer_init_js.append(f'    var {var_name} = makeLayer(doc, {js_string(name)});')
    layer_init_block = "\n".join(layer_init_js)

    def layer_var(layer_name: str) -> str:
        return "layer_" + re.sub(r"[^A-Za-z0-9_]", "_", layer_name)

    element_js = []

    for el in elements:
        el_type = el["type"]
        el_id = el["id"]
        lv = layer_var(el["layer"])

        if el_type == "rounded_rect":
            mat = materials[el["material"]]
            element_js.append(
                f'    addRoundedRect({lv}, {js_string(el_id)}, {el["x"]}, {el["y"]}, {el["width"]}, {el["height"]}, {el["corner_radius"]}, {el["corner_radius"]}, {rgb_js(mat["fill_rgb"])}, {rgb_js(mat["stroke_rgb"])}, {default_stroke_width});'
            )

        elif el_type == "bridge_array":
            mat = materials[el["material"]]
            count = el["count"]
            height = el["height"]
            width = el["end_x"] - el["start_x"]
            center_y = el["center_y"]
            spacing_y = el["spacing_y"]
            first_center_y = center_y + (count - 1) * spacing_y / 2
            for i in range(count):
                top = first_center_y - i * spacing_y + height / 2
                element_js.append(
                    f'    addRoundedRect({lv}, {js_string(el_id + "_" + str(i+1))}, {el["start_x"]}, {top}, {width}, {height}, {el["corner_radius"]}, {el["corner_radius"]}, {rgb_js(mat["fill_rgb"])}, {rgb_js(mat["stroke_rgb"])}, {default_stroke_width});'
                )

        elif el_type == "text":
            size = el.get("size_pt", default_font_size)
            element_js.append(
                f'    addText({lv}, {js_string(el_id)}, {js_string(el["text"])}, {el["x"]}, {el["y"]}, {size}, {rgb_js(el["color_rgb"])}, fontName);'
            )

        elif el_type == "line":
            sw = el.get("stroke_width_pt", default_stroke_width)
            element_js.append(
                f'    addLine({lv}, {js_string(el_id)}, {el["x1"]}, {el["y1"]}, {el["x2"]}, {el["y2"]}, {rgb_js(el["stroke_rgb"])}, {sw});'
            )

        elif el_type == "arrow":
            sw = el.get("stroke_width_pt", default_stroke_width)
            element_js.append(
                f'    addArrow({lv}, {js_string(el_id)}, {el["x1"]}, {el["y1"]}, {el["x2"]}, {el["y2"]}, {rgb_js(el["stroke_rgb"])}, {sw});'
            )

        label = el.get("label")
        if label:
            label_lv = layer_var(label["layer"])
            element_js.append(
                f'    addText({label_lv}, {js_string(el_id + "_label")}, {js_string(label["text"])}, {label["x"]}, {label["y"]}, {label["size_pt"]}, {rgb_js(label["color_rgb"])}, fontName);'
            )

    element_block = "\n".join(element_js)

    return f"""// SciFig Agent MVP 0.3
// Generated from FigureSpec: {figure_id}
// Generic elements renderer, ASCII-safe, compatibility mode.

function rgb(r, g, b) {{
    var c = new RGBColor();
    c.red = r;
    c.green = g;
    c.blue = b;
    return c;
}}

function makeLayer(doc, name) {{
    var layer = doc.layers.add();
    layer.name = name;
    return layer;
}}

function addRect(layer, name, left, top, width, height, fillColor, strokeColor, strokeWidth, stroked) {{
    var item = layer.pathItems.rectangle(top, left, width, height);
    item.name = name;
    item.filled = true;
    item.fillColor = fillColor;
    item.stroked = stroked;
    if (stroked) {{
        item.strokeColor = strokeColor;
        item.strokeWidth = strokeWidth;
    }}
    return item;
}}

function addRoundedRect(layer, name, left, top, width, height, radiusX, radiusY, fillColor, strokeColor, strokeWidth) {{
    var item = layer.pathItems.roundedRectangle(top, left, width, height, radiusX, radiusY);
    item.name = name;
    item.filled = true;
    item.fillColor = fillColor;
    item.stroked = true;
    item.strokeColor = strokeColor;
    item.strokeWidth = strokeWidth;
    return item;
}}

function addText(layer, name, text, left, top, size, color, fontName) {{
    var tf = layer.textFrames.add();
    tf.name = name;
    tf.contents = text;
    tf.position = [left, top];
    tf.textRange.characterAttributes.size = size;
    tf.textRange.characterAttributes.fillColor = color;
    try {{
        tf.textRange.characterAttributes.textFont = app.textFonts.getByName(fontName);
    }} catch (e) {{}}
    return tf;
}}

function addLine(layer, name, x1, y1, x2, y2, strokeColor, strokeWidth) {{
    var line = layer.pathItems.add();
    line.name = name;
    line.stroked = true;
    line.filled = false;
    line.strokeColor = strokeColor;
    line.strokeWidth = strokeWidth;
    line.setEntirePath([[x1, y1], [x2, y2]]);
    return line;
}}

function addArrow(layer, name, x1, y1, x2, y2, strokeColor, strokeWidth) {{
    addLine(layer, name + "_line", x1, y1, x2, y2, strokeColor, strokeWidth);
    var angle = Math.atan2(y2 - y1, x2 - x1);
    var headLen = 16;
    var a1 = angle + Math.PI * 0.82;
    var a2 = angle - Math.PI * 0.82;
    var hx1 = x2 + headLen * Math.cos(a1);
    var hy1 = y2 + headLen * Math.sin(a1);
    var hx2 = x2 + headLen * Math.cos(a2);
    var hy2 = y2 + headLen * Math.sin(a2);
    addLine(layer, name + "_head_1", x2, y2, hx1, hy1, strokeColor, strokeWidth);
    addLine(layer, name + "_head_2", x2, y2, hx2, hy2, strokeColor, strokeWidth);
}}

function main() {{
    var doc = app.documents.add(DocumentColorSpace.RGB, {canvas["width_pt"]}, {canvas["height_pt"]});
    var fontName = {js_string(font_name)};
    var bgLayer = makeLayer(doc, "00_background");
    addRect(bgLayer, "white_background", 0, {canvas["height_pt"]}, {canvas["width_pt"]}, {canvas["height_pt"]}, {rgb_js(canvas["background_rgb"])}, rgb(20,20,20), 1, false);

{layer_init_block}

{element_block}

    app.activeDocument = doc;
}}

try {{
    main();
    alert("SciFig generic-elements script ran successfully.");
}} catch (e) {{
    alert("SciFig script error:\\n" + e + "\\nLine: " + e.line);
}}
"""
