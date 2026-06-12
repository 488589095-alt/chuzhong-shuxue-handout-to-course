# Generator Architecture

Use this reference when writing a PPT generation script for this skill.

## Recommended Structure

```text
GaotuMathDeckBuilder
├── input loading
├── DOCX section parser
├── formula/image extractor
├── reference deck inspector
├── slide role mapper
├── page builders
└── validation hooks
```

## Data Model

Use explicit objects or dictionaries for:

```python
Module(
    title: str,
    knowledge_blocks: list[KnowledgeBlock],
    examples: list[Example],
)

KnowledgeBlock(
    title: str,
    paragraphs: list[ParagraphWithMath],
    image: Optional[ImageAsset],
)

Example(
    number: int,
    source: str,
    stem: list[ParagraphWithMath],
    subquestions: list[ParagraphWithMath],
    image: Optional[ImageAsset],
)
```

## Parsing Rules

- `Heading 1` starts a module unless it is `知识结构`, `考情分析`, or `课后练习`.
- `Heading 2` starts a module subsection.
- `知识精讲` paragraphs become knowledge blocks.
- `经典例题` paragraphs matching `例\d+` become examples.
- `课后练习` paragraphs matching `练\d+` are optional extension content.
- Extract text and OMML together from paragraph XML; never use only `para.text` when formulas exist.
- Treat blank VML image paragraphs as assets belonging to the nearest preceding knowledge/example item.

## Reference Deck Strategy

When the reference PPT has only `DEFAULT` layout:

1. Use slide XML, not only `python-pptx`, to find text-bearing shapes.
2. Identify role shapes by:
   - existing text (`知识导航`, `01`, module title)
   - relative coordinates
   - shape id/name
3. Duplicate a specimen slide for each page type.
4. Replace text in role shapes while preserving all other shapes.
5. Replace or reposition the diagram image in the existing image slot.

Do not create new decorative boxes when a specimen shape already exists.

## Page Builders

### Cover

Clone cover specimen and update lesson number/title/teacher only.

### Module Divider

Clone module divider specimen. Replace module label and module title.

### Knowledge Navigation

Clone knowledge specimen. Replace only the body textbox and keep header `知识导航`.

Split if:
- More than one long numbered concept exists.
- A block contains a separate `注意：`.
- Text overflows after reducing line spacing once.

### Example

Clone example specimen. Replace number box, problem text, and image.

Split if:
- The example has multiple explicit subquestions.
- The reference specimen split the same type in the case deck.
- Combined text would push the diagram or bottom decoration.

Repeat the same two-digit example number on split slides.

## Overflow Policy

1. Use reference font size and paragraph spacing.
2. If body text overflows, reduce line spacing before reducing font size.
3. If still overflowing, split into another slide.
4. Record any shrink/split action in a generation report.

## Deliverables

Each generation run should produce:
- `.pptx`
- Optional JSON generation report
- Validation report from `validate_generated_ppt.py`

