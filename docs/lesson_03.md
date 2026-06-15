# Lesson 03 - Generic Elements System

## Why this step matters

MVP 0.2 still encoded a specific layout:
`substrate`, `left_pad`, `right_pad`, `bridge_array`.

That is useful, but not scalable.

MVP 0.3 introduces a general `elements` array:

```json
{
  "elements": [
    {"type": "rounded_rect", "...": "..."},
    {"type": "bridge_array", "...": "..."},
    {"type": "text", "...": "..."}
  ]
}
```

Now the compiler is no longer "for one figure".
It is becoming "for a figure language".

## What this unlocks

1. New element types can be added independently.
2. LLMs can target a generic schema.
3. Different scientific figures can share the same compiler.

## Next step

MVP 0.4 should add:
- `laser_beam`
- `process_arrow`
- `image_frame`
- `scale_bar`
- simple multi-panel support
