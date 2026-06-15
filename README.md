# SciFig Agent MVP 0.3

This version upgrades the product from a single fixed layout to a **generic elements system**.

## Pipeline

```text
FigureSpec JSON
-> validator
-> generic JSX renderer
-> Adobe Illustrator editable vector figure
```

## Supported element types

```text
rounded_rect
bridge_array
text
line
arrow
```

## Run

```bash
python src/compiler.py examples/lig_ag_lig_elements.json -o output/lig_ag_lig_elements.generated.jsx
```

Then in Illustrator:

```text
File -> Scripts -> Other Script... -> output/lig_ag_lig_elements.generated.jsx
```

## Try modifications

- Change bridge count from 3 to 5.
- Move one label by editing x and y.
- Add a new text element.
- Change a material color in `materials`.

This is the first version that behaves like a real figure compiler rather than a one-off template.
