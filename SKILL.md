---
name: "nail-vision-ai"
description: "Create Xiaohongshu-ready nail-art images from a nail reference image plus written requirements. Use when the user wants to preserve or adapt a manicure's pattern, colors, finish, nail shape/length, hand-model appearance, and scene; generate a nail showcase image, variants, or a structured nail-design brief."
---

# Nail Vision AI

Create a polished nail showcase while treating the supplied manicure as the source of truth. Prioritize fidelity in this order: nail-art pattern and placement, color/material/finish, requested scene, then hand-model styling.

## Intake

Accept a reference image and free-form requirements. Extract a brief using [references/nail-spec.md](references/nail-spec.md). Ask one short question only if a missing detail would materially change the outcome; otherwise use the defaults below.

- Deliverable: one vertical Xiaohongshu showcase image.
- Model: an adult feminine hand, fair and slender, natural joints and believable skin texture.
- Framing: close-up hand and nails; no face.
- Finish: realistic editorial beauty photography, sharp nail focus, no text or watermark.

For a request without a reference image, label the design as an original concept rather than claiming faithful preservation.

## Reference-fidelity workflow

1. Inspect the reference. Record each visible nail's shape, length, base color, finish, art, decorations, and placement. Do not infer hidden details as facts.
2. Convert the request into the brief. Make explicit which requirements are **locked** and which can be interpreted creatively.
3. Use the image-generation workflow. Treat the image as an edit target when preservation is required. State invariants in the prompt: preserve the design, per-nail pattern placement, palette, finish, and requested shape/length; change only the hand pose, lighting, or background.
4. Use [references/prompt-templates.md](references/prompt-templates.md) to build a compact production prompt. Describe the scene and camera after the locked design.
5. Inspect the result before delivering it. Check nail count, anatomy, pattern placement, color, unwanted jewelry, background clutter, and watermarks. If a locked design detail drifted, retry once with that detail named more precisely.
6. Deliver the image plus a compact record: design brief, final prompt, and any fidelity limitation. Never claim an exact match when the result differs from the reference.

## Guardrails

- Do not redesign a locked nail art detail to make it more aesthetic.
- Do not add rings, bracelets, logos, text, extra fingers, extra nails, or a face unless requested.
- Keep hand models clearly adult. Do not imitate a real person's identity.
- If the reference cannot be read well, say which nails/details are ambiguous and ask for a clearer close-up or permission to interpret them.

## Variants and batches

Lock the same manicure brief for every variant. Change exactly one declared variable per variant (for example scene, pose, or lighting). Name outputs with the design slug and variant, and keep a manifest of prompt and settings. Read [references/prompt-templates.md](references/prompt-templates.md) for the batch structure.

## Helper

Use `scripts/create_prompt.py` when the user gives structured JSON or when a repeatable prompt record is useful. It validates required design fields and creates a Markdown brief; it does not generate images.
