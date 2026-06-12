# Gaotu Math Handout To Course Skills

This repository packages reusable Codex skills for converting Gaotu math handouts into editable PPT courseware aligned to a reference deck.

## Included Skills

- `skills/gt-junior-math-handout-to-ppt`
  - Converts Gaotu junior-middle-school math DOCX/PDF handouts into editable PPTX courseware.
  - Optimized for reference-deck alignment, formula-heavy examples, diagrams, and Beijing junior math specimen decks.
- `skills/gt-high-school-math-handout-to-ppt`
  - Converts Gaotu high-school math DOCX/PDF handouts into editable PPTX courseware.
  - Optimized for decks where the reference PPT uses handout screenshots that must be rebuilt as editable text, formulas, tables, and diagrams.

## Install Locally

Copy the desired skill folder into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R skills/gt-junior-math-handout-to-ppt ~/.codex/skills/
cp -R skills/gt-high-school-math-handout-to-ppt ~/.codex/skills/
```

Restart Codex after installation so the skills are discovered.

## Expected Inputs

Each conversion task usually needs:

- A teacher handout `.docx`
- A student or teacher PDF `.pdf` for page and visual cross-checking
- A reference PPT `.pptx` for layout, style, page rhythm, and chrome
- An output path for the generated PPTX

## Quality Bar

Generated PPT files should:

- Match the reference PPT page rhythm, title bars, labels, body regions, and visual style.
- Rebuild handout screenshots as editable text, formula text, tables, and selected diagrams.
- Avoid full-page DOCX/PDF screenshots unless explicitly requested.
- Keep math readable and editable while avoiding hundreds of raw native formula objects that can make PowerPoint buffer.
- Run the bundled validation scripts before delivery.

