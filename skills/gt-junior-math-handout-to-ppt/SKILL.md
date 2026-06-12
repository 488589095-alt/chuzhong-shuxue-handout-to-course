---
name: gt-junior-math-handout-to-ppt
description: Use when converting Gaotu junior-middle-school math handouts in DOCX/PDF into editable PPTX courseware aligned to a provided reference deck, especially for Beijing junior math, quadratic-function geometry, existence problems, formula-heavy examples, and handout-to-slide template optimization.
---

# Gaotu Junior Math Handout To PPT

## Purpose

Build editable Gaotu junior math PPT courseware from a handout while matching a reference PPT's content selection, page order, layout, style, and distribution. The default source of truth is the teacher DOCX; use the student PDF only for visual/page-number checks unless the DOCX is unavailable.

## When To Use

Use this skill for requests such as:
- "初中数学讲义转课件"
- "对齐参考PPT生成课件"
- "把这份数学讲义完整嵌入PPT"
- "参考第7讲动如脱兔搭建/优化讲义转课件skill"
- Any Gaotu junior math PPT generation that contains formulas, examples, diagrams, or module pages.

If the user only asks to test or repair an already generated PPT script, use `ppt-script-fix` after this skill's checks.

## Core Rules

1. Never paste full DOCX/PDF pages as slide screenshots unless explicitly requested.
2. Preserve editable text, OMML formulas, and extracted problem diagrams wherever possible.
3. Treat the reference PPT as a finished style specimen, not merely a layout-name template. If the deck has only `DEFAULT` layout, infer page types from slide XML shapes.
4. Clone or write into existing reference-page shapes for backgrounds, numbering boxes, text areas, decorative elements, and ending pages.
5. Keep lesson content complete within the selected PPT scope. If a reference deck drops "知识结构", "考情分析", or "课后练习", state that as a deliberate reference-alignment choice.
6. Split oversized examples by subquestion rather than shrinking text into unreadability.
7. Validate both content presence and typography/shape quality before delivery.

## Workflow

### 1. Intake

Collect these paths when available:
- Teacher handout `.docx`
- Student handout `.pdf`
- Reference PPT `.pptx`
- Optional output path and teacher name

Confirm whether the output should match the reference deck's scope exactly or include extra handout sections such as homework/practice.

### 2. Inspect Materials

Run:

```bash
python3 {SKILL_DIR}/scripts/inspect_math_handout.py --docx HANDOUT.docx --pptx REFERENCE.pptx --pdf STUDENT.pdf
```

Use the report to identify:
- Heading hierarchy and module boundaries
- Count and locations of OMML formulas
- VML/Drawing images and their neighboring problem numbers
- Reference slide order, visible text, shape positions, and page types
- Whether the PPT uses real layouts or a single `DEFAULT` canvas with custom shapes

For the 第7讲动如脱兔 specimen, read `references/deck7-dong-ru-tu-case.md`.

### 3. Map Handout To Slides

Create a mapping table before generating:

```text
讲义内容 -> PPT页型 -> 参考源页 -> 写入形状 -> 内容规则
模块标题 -> 模块分隔页 -> slide 2/11 -> module label + title -> 模块一/二 + Heading 1
知识精讲 -> 知识导航页 -> slide 3/4/12/13 -> big body textbox -> 按知识点或注意事项拆页
经典例题 -> 例题页 -> slide 5-10/14-18 -> number box + problem textbox + diagram image -> 题号两位数，必要时按小问拆页
结尾 -> 结束页 -> slide 19 -> ending text shapes -> 保留参考文案和背景
```

Do not guess placeholder indexes when the deck has no placeholders. Use XML shape id/name, relative position, and existing text to find roles.

### 4. Generate

Follow `references/generator-architecture.md` for script structure and `references/math-typography.md` for formula/Latin typography rules.

Generation should:
- Duplicate reference pages by page type, then replace text/images in the role shapes.
- Remove unused specimen text while preserving background and decorations.
- Use DOCX OMML for formulas; do not rely on `paragraph.text` when math exists.
- Extract VML images from DOCX and match them to the nearest preceding `例N` or `练N`.
- Insert diagrams into the reference image slot, preserving aspect ratio.
- Use existing reference font sizes first; only shrink with a recorded overflow reason.

### 5. Validate

Run:

```bash
python3 {SKILL_DIR}/scripts/validate_generated_ppt.py --pptx OUTPUT.pptx
```

Then also run the typography checker from `ppt-new-template` when formulas are present:

```bash
python3 {PPT_NEW_TEMPLATE_SKILL_DIR}/scripts/check_typography.py OUTPUT.pptx
```

Use the `ppt-new-template` typography checker when that skill is available in the current Codex environment. If it is not installed, run an equivalent local typography audit for italic variables, upright functions/units, overflow, and off-slide text.

Validation must cover:
- Page order and count
- Module names
- Example numbers and repeated numbers for split examples
- Body text and formulas present
- Diagram count and placement
- No full-page handout screenshots
- No off-template white cards/backgrounds
- Math variables/functions/unit typography

## Output Notes

In the final response, report:
- Output PPT path
- Which handout sections were included/excluded
- Slide count and page sequence
- Validation commands run and any remaining risks
