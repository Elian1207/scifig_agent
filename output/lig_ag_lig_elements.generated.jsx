// SciFig Agent MVP 0.3
// Generated from FigureSpec: lig_ag_lig_elements_v003
// Generic elements renderer, ASCII-safe, compatibility mode.

function rgb(r, g, b) {
    var c = new RGBColor();
    c.red = r;
    c.green = g;
    c.blue = b;
    return c;
}

function makeLayer(doc, name) {
    var layer = doc.layers.add();
    layer.name = name;
    return layer;
}

function addRect(layer, name, left, top, width, height, fillColor, strokeColor, strokeWidth, stroked) {
    var item = layer.pathItems.rectangle(top, left, width, height);
    item.name = name;
    item.filled = true;
    item.fillColor = fillColor;
    item.stroked = stroked;
    if (stroked) {
        item.strokeColor = strokeColor;
        item.strokeWidth = strokeWidth;
    }
    return item;
}

function addRoundedRect(layer, name, left, top, width, height, radiusX, radiusY, fillColor, strokeColor, strokeWidth) {
    var item = layer.pathItems.roundedRectangle(top, left, width, height, radiusX, radiusY);
    item.name = name;
    item.filled = true;
    item.fillColor = fillColor;
    item.stroked = true;
    item.strokeColor = strokeColor;
    item.strokeWidth = strokeWidth;
    return item;
}

function addText(layer, name, text, left, top, size, color, fontName) {
    var tf = layer.textFrames.add();
    tf.name = name;
    tf.contents = text;
    tf.position = [left, top];
    tf.textRange.characterAttributes.size = size;
    tf.textRange.characterAttributes.fillColor = color;
    try {
        tf.textRange.characterAttributes.textFont = app.textFonts.getByName(fontName);
    } catch (e) {}
    return tf;
}

function addLine(layer, name, x1, y1, x2, y2, strokeColor, strokeWidth) {
    var line = layer.pathItems.add();
    line.name = name;
    line.stroked = true;
    line.filled = false;
    line.strokeColor = strokeColor;
    line.strokeWidth = strokeWidth;
    line.setEntirePath([[x1, y1], [x2, y2]]);
    return line;
}

function addArrow(layer, name, x1, y1, x2, y2, strokeColor, strokeWidth) {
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
}

function main() {
    var doc = app.documents.add(DocumentColorSpace.RGB, 1200, 700);
    var fontName = "ArialMT";
    var bgLayer = makeLayer(doc, "00_background");
    addRect(bgLayer, "white_background", 0, 700, 1200, 700, rgb(255, 255, 255), rgb(20,20,20), 1, false);

    var layer_05_text_labels = makeLayer(doc, "05_text_labels");
    var layer_01_PI_substrate = makeLayer(doc, "01_PI_substrate");
    var layer_02_LIG_pads = makeLayer(doc, "02_LIG_pads");
    var layer_03_Ag_bridges = makeLayer(doc, "03_Ag_bridges");
    var layer_04_arrows_dimensions = makeLayer(doc, "04_arrows_dimensions");

    addText(layer_05_text_labels, "panel_label", "(a)", 70, 630, 32, rgb(20, 20, 20), fontName);
    addRoundedRect(layer_01_PI_substrate, "pi_substrate", 165, 255, 870, 115, 24, 24, rgb(235, 235, 235), rgb(130, 130, 130), 2);
    addText(layer_05_text_labels, "pi_substrate_label", "PI substrate", 510, 225, 24, rgb(20, 20, 20), fontName);
    addRoundedRect(layer_02_LIG_pads, "left_lig_pad", 250, 405, 230, 120, 16, 16, rgb(48, 48, 48), rgb(20, 20, 20), 2);
    addText(layer_05_text_labels, "left_lig_pad_label", "LIG pad", 298, 475, 24, rgb(255, 255, 255), fontName);
    addRoundedRect(layer_02_LIG_pads, "right_lig_pad", 720, 405, 230, 120, 16, 16, rgb(48, 48, 48), rgb(20, 20, 20), 2);
    addText(layer_05_text_labels, "right_lig_pad_label", "LIG pad", 768, 475, 24, rgb(255, 255, 255), fontName);
    addRoundedRect(layer_03_Ag_bridges, "ag_bridge_group_1", 480, 401.0, 240, 22, 8, 8, rgb(190, 190, 190), rgb(90, 90, 90), 2);
    addRoundedRect(layer_03_Ag_bridges, "ag_bridge_group_2", 480, 361.0, 240, 22, 8, 8, rgb(190, 190, 190), rgb(90, 90, 90), 2);
    addRoundedRect(layer_03_Ag_bridges, "ag_bridge_group_3", 480, 321.0, 240, 22, 8, 8, rgb(190, 190, 190), rgb(90, 90, 90), 2);
    addText(layer_05_text_labels, "ag_bridge_group_label", "Ag bridges", 525, 445, 24, rgb(20, 20, 20), fontName);
    addArrow(layer_04_arrows_dimensions, "arrow_to_ag", 600, 420, 600, 379, rgb(20, 20, 20), 2);
    addArrow(layer_04_arrows_dimensions, "arrow_to_pi", 600, 240, 600, 255, rgb(20, 20, 20), 2);
    addLine(layer_04_arrows_dimensions, "main_dimension_line", 250, 555, 950, 555, rgb(20, 20, 20), 2);
    addLine(layer_04_arrows_dimensions, "left_tick", 250, 545, 250, 565, rgb(20, 20, 20), 2);
    addLine(layer_04_arrows_dimensions, "right_tick", 950, 545, 950, 565, rgb(20, 20, 20), 2);
    addText(layer_05_text_labels, "dimension_title", "LIG-Ag-LIG conductive bridge", 410, 590, 24, rgb(20, 20, 20), fontName);
    addText(layer_05_text_labels, "generator_note", "Generated by SciFig Agent MVP 0.3: generic elements", 290, 95, 18, rgb(80, 80, 80), fontName);

    app.activeDocument = doc;
}

try {
    main();
    alert("SciFig generic-elements script ran successfully.");
} catch (e) {
    alert("SciFig script error:\n" + e + "\nLine: " + e.line);
}
