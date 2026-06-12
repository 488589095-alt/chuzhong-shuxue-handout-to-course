# High School Math Typography

Use for formula-heavy high-school math decks.

## Source Priority

1. DOCX OMML formulas.
2. DOCX text runs around formulas.
3. DOCX tables.
4. Cropped diagram images.
5. PDF only as visual cross-check.

## Formula Requirements

Preserve, as math formatting rather than plain text when possible:

- Fractions such as `x^2/a^2 + y^2/b^2 = 1`
- Superscripts/subscripts for `F_1`, `F_2`, `x_0`, `y_0`
- Roots, absolute values, vectors, angles, degrees, inequalities
- Greek letters such as `θ`, `λ`, `π`
- Eccentricity expressions involving `e=c/a`
- Piecewise or multi-line derivations

## Variable Styling

Italic Times New Roman in math context:

- Single-letter variables: `a,b,c,e,k,x,y,m,n,t,P,Q,A,B,C,F,O,M,N`
- Coordinate symbols such as `x_0`, `y_0`

Upright in math context:

- Functions: `sin`, `cos`, `tan`, `cot`, `lg`, `ln`, `log`, `max`, `min`
- Geometry abbreviations: `Rt`, `SSS`, `SAS`, `ASA`, `AAS`, `HL`
- Operators, numbers, units, punctuation, `π`

Chinese prose:

- Do not italicize Latin letters used as labels in source metadata or ordinary prose.

## Layout Rules

- Formula-heavy proof pages should prefer 18-24 pt body text and split pages rather than shrinking below readability.
- Answer/解析 pages should preserve line breaks for derivation steps.
- Choices can be arranged in two columns if short; otherwise stack vertically.
- Keep stars, source tags, and difficulty labels editable.

## Validation

Run the shared typography checker:

```bash
python3 {PPT_NEW_TEMPLATE_SKILL_DIR}/scripts/check_typography.py OUTPUT.pptx
```

If native math insertion is not possible in the generation environment, the final report must explicitly state the fallback and list affected slides.
