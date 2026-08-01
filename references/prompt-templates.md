# Prompt templates

## Reference-faithful showcase

```text
Use case: identity-preserve
Asset type: vertical Xiaohongshu nail-art showcase
Input image: the supplied manicure reference; use it as the edit target
Primary request: Present the exact manicure from the reference on an adult feminine hand.
Locked nail design: Preserve every visible nail's [shape], [length], [base colors], [finish], and [per-nail art placement]. Do not redesign, simplify, recolor, or move the nail art.
Hand model: [hand-model]. Natural anatomy, five fingers, proportionate cuticles.
Scene/backdrop: [scene].
Composition/framing: close-up three-quarter hand pose, nails facing camera, vertical 3:4 composition, nails in sharp focus.
Lighting/mood: soft natural editorial beauty lighting, [mood].
Constraints: change only hand pose, environment, and lighting; preserve the locked nail design. No face, no rings, no bracelets, no duplicate fingers, no extra nails, no text, no logo, no watermark.
```

## Original concept

```text
Use case: photorealistic-natural
Asset type: vertical Xiaohongshu nail-art showcase
Primary request: Create an original manicure using this design brief: [brief].
Hand model: [hand-model].
Scene/backdrop: [scene].
Composition/framing: close-up hand, nails facing camera, vertical 3:4 composition, sharp nail focus.
Constraints: five-finger natural hand anatomy; no face, no jewelry, no text, no logo, no watermark.
```

## Batch manifest

Keep these fields identical in every row: `design_name`, `source`, `locked_elements`, `art_by_nail`, `avoid`. Change one field in `variant_change` only.

```json
[
  {"id":"01-cafe","variant_change":"summer cafe scene","status":"planned"},
  {"id":"02-window","variant_change":"soft window-light scene","status":"planned"},
  {"id":"03-garden","variant_change":"spring garden scene","status":"planned"}
]
```
