---
name: gt-high-school-math-handout-to-ppt
description: Use when converting Gaotu high-school math handouts in DOCX/PDF into editable PPTX courseware aligned to a reference deck, especially when the reference PPT contains handout screenshots that must be rebuilt as editable text, formulas, tables, and diagrams.
---

# Gaotu High School Math Handout To PPT

## Purpose

Build a reusable, template-adaptive workflow for converting Gaotu high-school math handouts into editable PPT courseware. The skill must learn each supplied reference PPT's page rhythm, chrome, title bars, labels, and body regions, then generate a PPT from the handout without copying full handout screenshots.

This is a skill for many high-school math handouts and many PPT templates, not a one-off generator for a single lesson.

## When To Use

Use this skill for:
- "高中数学讲义转课件"
- "参考高中PPT生成可编辑课件"
- "PPT里讲义截图要转成文字和公式"
- Gaotu high-school math decks with analytic geometry, functions, derivatives, sequence, probability, or formula-heavy examples.

If the request is only to repair an existing generated script or visual output, use this skill for diagnosis, then use `ppt-script-fix`.

## Core Rules

1. DOCX is the primary content source; PDF is a visual/page-number cross-check.
2. Reference PPT is a style, page-sequence, and layout-region source, not a content screenshot source.
3. Any slide whose main body is a large handout screenshot must be rebuilt with editable text, formula formatting, editable tables where feasible, and separate diagram images.
4. Keep diagrams, coordinate figures, and geometric sketches as images when redrawing them would reduce accuracy; never keep题干、选项、答案、解析 as flattened screenshots.
5. Preserve formula semantics from DOCX OMML, but do not bulk-copy hundreds of raw Word OMML objects into PPT. Use the formula strategy in `references/formula-performance-rules.md`.
6. Split dense proof or解析 pages by logical block; do not compress formula-heavy content into unreadable 10 pt text.
7. Before generating a full PPT, produce and inspect a template mapping. If the mapping is weak, generate a small aligned sample first.
8. Validate for screenshot residue, editable text coverage, formula formatting, performance risk, and template fidelity before delivery.

## Workflow

### 1. Intake

Collect:
- Teacher handout `.docx`
- Teacher/student PDF `.pdf`
- Reference PPT `.pptx`
- Desired output scope: full reference deck, class-core only, or sample/prototype

If the reference PPT includes appendix/template-material slides, identify whether they are instructional output or reusable template pages.

### 2. Inspect Materials

Run:

```bash
python3 {SKILL_DIR}/scripts/inspect_high_school_math_materials.py --docx HANDOUT.docx --pptx REFERENCE.pptx --pdf HANDOUT.pdf
python3 {SKILL_DIR}/scripts/analyze_template_profile.py --pptx REFERENCE.pptx --out template_profile.json
```

Use the report to identify:
- DOCX headings, examples, tables, OMML formula count, and VML image count
- Reference slide count, large-image screenshot candidates, title-bar pages, body regions, section dividers, examples, practice, answers, and template pages
- PDF page count and lesson page markers

For the 第11讲椭双性质精讲 specimen, read `references/deck11-conics-case.md`.

### 3. Build A Mapping Plan

Before writing a PPT, create a `mapping_plan.md` or JSON file. The plan must include:

- Which reference slides are reusable page types.
- Which shapes are chrome/title/header/footer and must be preserved.
- Which pictures are body screenshots and must be removed.
- The inferred body writing region for each page type.
- The handout section or example that maps to each output page.
- Formula strategy per page: native equation, editable linear math text, table/grid, or cropped diagram.

Use `references/template-adaptive-workflow.md` for the required mapping fields.

### 4. Map Reference Rhythm To Editable Pages

Create a mapping table:

```text
参考PPT页型 -> 讲义内容源 -> 输出策略
封面/课程总览 -> PPT text shapes + DOCX title -> edit in place
考情分析/真题呈现 -> DOCX tables/PDF visual check -> editable table/text, not screenshot
模块分隔页 -> PPT text shapes -> edit in place
知识精讲 -> DOCX知识体系/公式段/表格 -> editable text + OMML formulas + selected diagrams
附页证明 -> DOCX证明段落 -> split into editable proof pages
典例讲练标题页 -> PPT title-bar shapes -> clone title bar
典例正文截图页 -> DOCX例题/答案/解析 -> rebuild body as editable text/formulas
随堂练习/课后测/答案解析 -> DOCX/PDF scoped content -> rebuild as editable question/answer pages
模板素材页 -> reference only -> exclude unless user asks
```

### 5. Generate

Follow:
- `references/template-adaptive-workflow.md`
- `references/screenshot-rebuild-rules.md`
- `references/high-school-math-typography.md`
- `references/formula-performance-rules.md`
- `references/deck11-conics-case.md` for the specimen mapping

Generation should:
- Clone title/chrome pages from the reference deck.
- For screenshot body pages, preserve header/footer/page markers but replace the screenshot with editable body content.
- Extract DOCX formulas and convert them according to the formula-performance rules. Avoid creating a PPT with hundreds of raw OMML objects that causes opening/rendering stalls.
- Convert DOCX tables to editable PowerPoint tables or carefully aligned text grids.
- Match problem images to nearby examples, but keep only the diagram region, not the whole handout page.

### 6. Validate

Run:

```bash
python3 {SKILL_DIR}/scripts/validate_editable_math_ppt.py --pptx OUTPUT.pptx --case deck11
python3 {PPT_NEW_TEMPLATE_SKILL_DIR}/scripts/check_typography.py OUTPUT.pptx
```

Validation must check:
- Large-image screenshot residue
- Slides with almost no editable text
- Expected module and example labels
- Formula/math object presence
- Formula-object performance budget
- Title-bar/page-marker continuity
- No handout page images used as main body

Use the `ppt-new-template` typography checker when that skill is available in the current Codex environment. If it is not installed, run an equivalent local typography audit for italic variables, upright functions/units, overflow, and off-slide text.

If the deck opens slowly or gets stuck buffering, treat it as a failed generation even if XML checks pass.

## Delivery Notes

Report:
- Output path
- Slide count and included scope
- Screenshot pages rebuilt vs remaining large diagrams
- Formula preservation method and formula-object count
- Validation results and remaining risks
