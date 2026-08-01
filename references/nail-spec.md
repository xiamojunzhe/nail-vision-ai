# Nail design brief

Use only fields supported by the source or the user's instructions. Mark uncertain fields as `unknown`.

```json
{
  "design_name": "optional-short-slug",
  "source": "reference-image | original-concept",
  "nail_shape": "short-square | short-coffin | oval | almond | stiletto | unknown",
  "length": "short | medium | long | unknown",
  "base_color": ["milky pink"],
  "finish": ["glossy"],
  "art_by_nail": {
    "thumb": "description and placement",
    "index": "description and placement",
    "middle": "description and placement",
    "ring": "description and placement",
    "pinky": "description and placement"
  },
  "locked_elements": ["pattern placement", "palette", "finish"],
  "allowed_changes": ["hand pose", "background"],
  "scene": "summer afternoon cafe",
  "hand_model": "fair, slender adult feminine hand",
  "avoid": ["rings", "text", "watermarks", "complex background"]
}
```

For a multi-hand reference, create one brief per distinct design. Describe art placement with directional terms such as `thin gold arc along left sidewall`, not vague labels such as `pretty gold line`.
