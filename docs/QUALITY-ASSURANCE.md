# Quality assurance

Bytebill 1.0.0 passed deterministic atlas validation, three independent blind direction reviews, and an independent final visual review on 2026-07-14.

No image-generation repair iteration was required during release QA. The desktop atlas is byte-identical to the approved pre-release atlas.

## Desktop v2 package

| Check | Result |
| --- | --- |
| Format | WebP with RGBA transparency |
| Dimensions | 1536 × 2288 pixels |
| Cell geometry | 8 columns × 11 rows; 192 × 208 pixels per cell |
| Sprite contract | `spriteVersionNumber: 2` |
| Atlas validation | Pass; no errors or warnings |
| Transparent RGB residue | 0 pixels |
| Opaque chroma-key pixels | 0 pixels |
| Standard animation review | Pass for all nine rows |
| Cardinal directions | Pass for up, right, down, and left |
| Blind direction validation | Pass |
| Independent final visual QA | Pass |
| SHA-256 | `3A248207D37B2FD08D560AB0B9F63325B5F3FADD6C9F4E17F4AA2214C5A2D7D8` |

## Web upload

| Check | Result |
| --- | --- |
| Format | Transparent lossless WebP |
| Dimensions | 1536 × 1872 pixels |
| Cell geometry | 8 columns × 9 rows; 192 × 208 pixels per cell |
| Atlas validation | Pass; no errors or warnings |
| Transparent RGB residue | 0 pixels |
| File size | 1,941,504 bytes |
| SHA-256 | `09FEBB511EC110247FD0553824100BEFF86926A7471921EE477455CDC52D2C4A` |

## Reviewed warnings

Four intermediate directions have intentionally subtle vertical cues at final display size:

- `022.5°` and `067.5°` remain clearly screen-right and follow the upward portion of the ordered loop.
- `247.5°` remains clearly screen-left and follows the downward portion of the ordered loop.
- `292.5°` remains clearly screen-left and follows the upward portion of the ordered loop.

The blind majority marked those vertical axes as ambiguous, which is a review warning rather than a hard failure. Labeled normal-size review confirmed the correct quadrants and no loop reversal.

Continuity metrics also flagged the transitions `157.5° → 180°` and `337.5° → 0°`. Independent visual review found that the differences come from natural front-versus-profile perspective changes rather than registration jumps, identity drift, or scale popping.

Potential alpha-hole rows at `000°`, `022.5°`, and `337.5°` were visually confirmed as natural negative spaces between ears, feet, limbs, or tail—not transparent holes inside a filled body.

## Reproduce validation

```bash
python -m pip install Pillow
python scripts/validate_pet.py --desktop pet/bytebill --web dist/web/bytebill-upload.webp --scan-root .
```

The focused source material remains available as the [complete contact sheet](../assets/contact-sheet.png) and [look-direction sheet](../assets/look-directions.png).
