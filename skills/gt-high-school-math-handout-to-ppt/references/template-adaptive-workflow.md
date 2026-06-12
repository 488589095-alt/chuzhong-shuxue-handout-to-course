# Template-Adaptive Workflow

Use this reference to adapt the skill to different high-school math PPT templates.

## Required Artifacts

Every new template conversion should produce:

1. `template_profile.json`
   - slide count
   - page type candidates
   - reusable source slide numbers
   - title/header/footer/chrome shapes
   - body screenshot candidates
   - inferred body writing rectangles
2. `handout_profile.json`
   - heading tree
   - example list
   - table list
   - formula count
   - image/diagram list
3. `mapping_plan.md`
   - output slide sequence
   - reference source slide for each output slide
   - handout source block for each output slide
   - body region and overflow strategy
   - formula strategy
4. Generated PPTX.
5. QA report.

## Template Page Type Detection

Detect page types by shape text and geometry:

- Cover: lesson number/title/teacher.
- Course overview: many title/list shapes.
- Module divider: short module text centered or large.
- Chapter/point divider: `考点`, `模块`, `Part`.
- Knowledge: `知识精讲`, `方法与技巧`, `附页`, `概念讲解`.
- Example title: `典例讲练`, numeric marker, page marker such as `P122`, difficulty tag.
- Example body: usually follows an example title page and may be only one large picture.
- Practice/test: `随堂练习`, `课后测`, `课堂巩固`.
- Answer: `答案解析`.
- Template/material/next-lesson pages: remove unless requested.

## Body Region Detection

For screenshot pages:

- Use the large screenshot bounds as the first candidate body region.
- If the screenshot fills the full page, preserve top/bottom chrome and use an inner margin rectangle.
- If the previous slide is an example title page, inherit its header labels and use the screenshot bounds from the body slide.

For non-screenshot pages:

- Keep existing editable body shapes when present.
- Replace only shapes classified as content body, not decorative chrome.

## Mapping Rules

- Do not map by slide number alone. Combine reference page type, surrounding slide context, and handout section order.
- Example title pages map to example body blocks in order unless the reference title contains a specific topic tag.
- Knowledge pages map to handout `知识体系`, `知识精讲`, formulas, methods, and tables.
- Practice/answer pages map to explicitly present exercises if available. If not, build short review/checkpoint pages from the last taught examples; never leave placeholder text.

## Output Strategy

For a new template, first generate:

- a 2-4 slide aligned sample covering one knowledge page and one example page;
- validate visual alignment and editability;
- then generate full deck.

Full-deck generation should run in sections and validate after each section so performance issues appear early.

