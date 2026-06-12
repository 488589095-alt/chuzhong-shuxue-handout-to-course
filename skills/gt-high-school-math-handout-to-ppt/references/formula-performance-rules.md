# Formula Performance Rules

High-school math decks can contain hundreds of formulas. A deck can pass XML
checks but still hang in PowerPoint/WPS if too many complex OMML objects are
inserted.

## Hard Lesson

The 第11讲 full-generation experiment produced a 22 MB PPT with more than 1000
`m:oMath` objects. It passed structural checks but opened slowly/stalled because
PowerPoint/WPS had to parse too many equation objects. Do not repeat this.

## Formula Strategy

Use a three-tier strategy:

1. **Native equation objects**
   - Use for headline formulas, core definitions, final conclusions, and 1-3
     formulas per slide.
   - Recommended budget: no more than 8 native equation objects per slide and
     no more than 250 per deck unless render testing proves safe.
2. **Editable linear math text**
   - Use for dense derivation steps.
   - Keep text editable with Unicode superscripts/subscripts where acceptable,
     e.g. `x²/a² + y²/b² = 1`, `F₁`, `θ`, `λ`.
   - Apply Latin/variable styling where practical.
3. **Cropped diagram/image**
   - Use only for diagrams, coordinate sketches, or very complex formula blocks
     that cannot be reliably edited without harming render performance.
   - Do not use this for whole problem statements or解析.

## Conversion Rules

- Never bulk-copy raw Word OMML into PPT without normalization and counting.
- Remove zero-width spaces from formula text.
- Avoid deeply nested equation structures in dense proof pages; split pages or
  use editable linear math text.
- Keep important formulas visually formula-like even when not native OMML.

## Validation

The QA report must include:

- total native math object count;
- max math objects on a single slide;
- slides using editable linear formula fallback;
- slides using cropped formula/diagram images;
- open/render test result.

Fail the output if:

- PowerPoint/WPS stalls on open;
- total native math objects greatly exceed the budget without a successful
  render test;
- formulas are flattened into unreadable prose.

