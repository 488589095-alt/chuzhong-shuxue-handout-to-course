# 第7讲《动如脱兔》参考案例规则

Use this when the user provides the specimen files:

- `第7讲动如脱兔.docx`
- `第7讲动如脱兔学生版讲义.pdf`
- `【全国版】第七讲  动如脱兔.pptx`

## Material Facts

- Reference PPT: 19 slides, 4:3 canvas, only `DEFAULT` layout.
- Teacher DOCX: 84 paragraphs, 1 table, 194 OMML math objects, 13 VML problem images, 16 media files.
- Student PDF: 14 pages. Use for visual/page checks, not as the primary content source.

## Reference Page Sequence

```text
1  Cover
2  Module 1 divider: 特殊三角形存在性
3  Knowledge navigation: 等腰三角形存在性问题
4  Knowledge navigation: 直角三角形存在性问题
5  Example 01
6  Example 02
7  Example 03 part 1
8  Example 03 part 2
9  Example 04 part 1
10 Example 04 part 2
11 Module 2 divider: 平行四边形存在性
12 Knowledge navigation: 对点/对点法
13 Knowledge navigation: 注意
14 Example 05
15 Example 06 part 1
16 Example 06 part 2
17 Example 07 part 1
18 Example 07 part 2
19 Ending page
```

## Handout Scope Alignment

Included in PPT:
- `特殊三角形存在性`
- `平行四边形存在性`
- `知识精讲`
- `经典例题`
- Problem diagrams

Excluded by reference alignment:
- `知识结构`
- `考情分析`
- `课后练习`

If a user asks for "完整嵌入" and also wants reference alignment, state this tradeoff: the specimen PPT's "complete" scope means complete class-core content, not all handout sections. Ask only if the output must include `课后练习`; otherwise follow the reference.

## Slide Shape Roles

All coordinates are relative to slide width/height.

### Cover Page

- Lesson number text: `Text 0`, x=0.048, y=0.173, w=0.162, h=0.075, size 33.6 pt.
- Title text: `Text 1`, x=0.057, y=0.330, w=0.652, h=0.148, Alibaba PuHuiTi B, size 66 pt.
- Grade text: `Text 4`, x=0.078, y=0.567.
- Teacher text: `Text 5`, x=0.159, y=0.568.
- Do not replace the cover images/background.

### Module Divider

Use slides 2 and 11 as specimens.

- Module title: shape id 9, x=0.214, y=0.392, w=0.575, h=0.110, Alibaba PuHuiTi Bold, 48 pt, black.
- Module label: shape id 10, x=0.430, y=0.227, w=0.142, h=0.076, 33 pt.
- Keep top system text, year text, and all background pictures.

### Knowledge Navigation

Use slides 3, 4, 12, 13 as specimens.

- Header: shape text `知识导航`, x=0.151, y=0.067, w=0.189, h=0.076, Alibaba PuHuiTi Bold, 33 pt.
- Body textbox: shape id 6/name `name_1  2 3`, x=0.062, y=0.201, w=0.892, h=0.686.
- Body first-run style is usually 18 pt, bold, Chinese font close to 微软雅黑/宋体.
- Split rules:
  - One numbered knowledge point per slide for long items.
  - `注意：` and its numbered notes become their own slide.
  - Preserve formula runs, e.g. distance formula and coordinate sum formulas.

### Example Page

Use slides 5-10 and 14-18 as specimens.

- Problem textbox: shape id 13/name `文本框 12`, x=0.080, y≈0.045, w=0.882, variable height 0.236-0.390, 18 pt.
- Number box: shape id 11/name `name_01`, x=0.028, y=0.058, w=0.049, h=0.071, Alibaba PuHuiTi H, 28.05 pt, white text.
- Diagram slot: right side, usually x=0.69-0.77, y=0.29-0.42, w=0.15-0.21, h=0.25-0.32.
- Use two-digit numbers: `01`, `02`, ..., `07`.
- For split examples, repeat the same number on every slide.
- Include source tag at the front, converted from `例N【来源】` to `【来源】`.
- Multi-question split examples:
  - 例3: slide for stem + (1), then slide for (2).
  - 例4: slide for stem + (1), then slide for (2).
  - 例6: slide for stem + (1), then slide for (2).
  - 例7: slide for stem + (1), then slide for (2).

### Ending Page

Use slide 19 unchanged unless the user provides a different closing requirement.

- Main text: `本节课结束`
- Secondary text: `下节课我们再见啦～`

## Image Matching

DOCX VML image paragraphs are blank paragraphs immediately after or near problem paragraphs.

Observed mapping:

```text
例1 -> paragraph 024 image 750x707
例2 -> paragraph 027 image 818x766
例3 -> paragraph 031 image 379x575
例4 -> paragraph 035 image 733x827
知识导航模块2 -> paragraph 044 image 750x597
例5 -> paragraph 050 image 547x557
例6 -> paragraph 054 image 752x785
例7 -> paragraph 058 image 630x927
练1 -> paragraph 066 image 325x289
练3 -> paragraph 072 image 382x460
练4 -> paragraph 079 image 341x363
练5 -> paragraph 083 image 292x385
```

For the reference-aligned deck, only use images through 例7 plus the module-2 knowledge diagram.

## Required Content Checks

- PPT should have 19 slides if following the specimen scope.
- Example numbers should be: `01,02,03,03,04,04,05,06,06,07,07`.
- Module names should be exactly:
  - `特殊三角形存在性`
  - `平行四边形存在性`
- Knowledge headers should remain `知识导航`.
- Do not include `课后练习` unless the user explicitly requests an expanded deck.

