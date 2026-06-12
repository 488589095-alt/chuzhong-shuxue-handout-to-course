# Screenshot Rebuild Rules

Use this reference whenever a high-school math reference PPT contains handout screenshots.

## Classification

A slide is a screenshot body page when:

- It contains one large picture occupying more than about 45% of slide area.
- It has little or no editable text other than header/footer.
- Its picture includes paragraphs, options, answer,解析, tables, or formulas from the handout.

A slide is not a screenshot body page when:

- The large picture is only a decorative background.
- The picture is a mathematical diagram, coordinate figure, or geometry sketch and the surrounding text is editable.
- The slide is an intentional full-bleed visual cover or ending page.

## Rebuild Strategy

1. Keep or clone reference title/chrome shapes.
2. Remove the handout screenshot from the body.
3. Reconstruct content from DOCX in this order:
   - title/topic/source
   - problem statement
   - choices/options
   - answer
   -解析 or proof
   - diagrams as cropped figures
4. Split long解析 by reasoning steps.
5. Preserve page marker and example number from reference title bars when they carry course pacing.

## Tables

Convert tables to editable objects:

- Small comparison tables become PPT tables.
- Formula-heavy tables may become aligned text grids with editable formulas.
- Do not rasterize the whole table unless the user explicitly accepts non-editable output.

## Diagrams

Keep diagrams as images when:

- They contain coordinate axes, conic sketches, complex geometry, or handwritten-like construction.
- Redrawing would risk mathematical error.

Crop diagrams to figure bounds, not full DOCX/PDF page bounds.

## Validation Gate

A generated output fails if:

- A slide with instructional body content still has almost no editable text.
- A full handout page image remains.
- A question/answer/解析 block is only present in a picture.
- Formula-heavy content was flattened to plain prose with missing equation structure.

