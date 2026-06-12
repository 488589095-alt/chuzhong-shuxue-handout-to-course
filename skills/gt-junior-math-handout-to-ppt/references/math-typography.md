# Junior Math Typography Rules

Use this reference for formula-heavy junior math decks.

## Source Priority

1. DOCX OMML formula objects.
2. DOCX text runs surrounding OMML.
3. DOCX embedded images for diagrams.
4. Student PDF only for visual checking.

## OMML Preservation

- Copy OMML formula elements from DOCX into PPT text runs where possible.
- Remove zero-width spaces only when they break WPS/PPT rendering; do not lose formula positions.
- Normalize `limUpp` and other fragile OMML structures using the same approach as `ppt-new-template`.
- Never flatten formulas into plain text if the original DOCX has OMML.

## Latin, Variable, And Function Styling

Mathematical variables:
- Single Latin letters such as `x`, `y`, `a`, `b`, `A`, `B`, `P`, `Q` should be italic Times New Roman in math context.

Upright symbols:
- Functions: `sin`, `cos`, `tan`, `cot`, `sec`, `csc`, `lg`, `ln`, `log`
- Geometry criteria: `Rt`, `SSS`, `SAS`, `ASA`, `AAS`, `HL`
- Units: `cm`, `km`, `mm`, `dm`, `kg`, `mg`, `mL`, `ms`
- Constants and operators: `π`, numbers, `+`, `-`, `=`, `×`, `÷`, `≤`, `≥`

Mixed Chinese text:
- Do not italicize Latin letters that are part of ordinary Chinese prose labels, e.g. class labels or source metadata.

## PPT Text Rules

- Chinese font should explicitly set East Asian typeface, usually `微软雅黑`, unless copying an existing specimen shape with another verified Chinese font.
- Example problem text in the specimen uses 18 pt and a Times New Roman latin font with Chinese East Asian font.
- Number boxes use Alibaba PuHuiTi H, 28.05 pt, white text.
- Module divider titles use Alibaba PuHuiTi Bold, 48 pt.

## Validation

Run both:

```bash
python3 {SKILL_DIR}/scripts/validate_generated_ppt.py --pptx OUTPUT.pptx
python3 {PPT_NEW_TEMPLATE_SKILL_DIR}/scripts/check_typography.py OUTPUT.pptx
```

Inspect warnings for:
- Single-letter variables not italicized.
- Function names or geometry abbreviations incorrectly italicized.
- Missing East Asian font declarations.
- Missing formulas caused by `paragraph.text` extraction.
