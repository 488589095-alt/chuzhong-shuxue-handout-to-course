#!/usr/bin/env python3
"""Inspect Gaotu high-school math handout and reference PPT materials."""

from __future__ import annotations

import argparse
import re
import zipfile
from collections import Counter
from pathlib import Path

from lxml import etree


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
V_NS = "urn:schemas-microsoft-com:vml"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"

NS = {"w": W_NS, "m": M_NS, "v": V_NS, "r": R_NS, "p": P_NS, "a": A_NS}
SLIDE_W = 9144000
SLIDE_H = 6858000


def _style_map(zf: zipfile.ZipFile) -> dict[str, str]:
    if "word/styles.xml" not in zf.namelist():
        return {}
    root = etree.fromstring(zf.read("word/styles.xml"))
    styles = {}
    for style in root.xpath(".//w:style", namespaces=NS):
        sid = style.get(f"{{{W_NS}}}styleId")
        name = style.xpath("./w:name/@w:val", namespaces=NS)
        if sid and name:
            styles[sid] = name[0]
    return styles


def inspect_docx(path: Path) -> None:
    print(f"\nDOCX: {path}")
    with zipfile.ZipFile(path) as zf:
        root = etree.fromstring(zf.read("word/document.xml"))
        paragraphs = root.xpath(".//w:body/w:p", namespaces=NS)
        tables = root.xpath(".//w:tbl", namespaces=NS)
        media = [name for name in zf.namelist() if name.startswith("word/media/") and not name.endswith("/")]
        styles = _style_map(zf)

        print(f"paragraphs: {len(paragraphs)}")
        print(f"tables: {len(tables)}")
        print(f"omml formulas: {len(root.xpath('.//m:oMath', namespaces=NS))}")
        print(f"vml images: {len(root.xpath('.//v:imagedata', namespaces=NS))}")
        print(f"media files: {len(media)}")

        print("\nOutline and examples:")
        for idx, para in enumerate(paragraphs):
            plain = "".join(para.xpath(".//w:t/text()", namespaces=NS)).strip()
            math = "".join(para.xpath(".//m:t/text()", namespaces=NS)).strip()
            style_id = para.xpath("./w:pPr/w:pStyle/@w:val", namespaces=NS)
            style = styles.get(style_id[0], style_id[0]) if style_id else "Normal"
            if style.startswith("Heading") or style.startswith("标题"):
                print(f"{idx:03d} {style}: {plain}")
            elif re.match(r"^(例题|例)\d+", plain):
                print(f"{idx:03d} Example: {plain[:180]}")
                if math:
                    print(f"      math: {math[:160]}")
            elif plain in {"【答案】", "【解析】"}:
                print(f"{idx:03d} marker: {plain}")


def _slide_files(zf: zipfile.ZipFile) -> list[str]:
    return sorted(
        [name for name in zf.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", name)],
        key=lambda name: int(re.search(r"slide(\d+)", name).group(1)),
    )


def _large_pictures(root: etree._Element) -> list[tuple[float, float, float, float]]:
    pics = []
    for pic in root.xpath(".//p:pic", namespaces=NS):
        off = pic.xpath(".//a:xfrm/a:off", namespaces=NS)
        ext = pic.xpath(".//a:xfrm/a:ext", namespaces=NS)
        if not off or not ext:
            continue
        x = int(off[0].get("x", 0)) / SLIDE_W
        y = int(off[0].get("y", 0)) / SLIDE_H
        w = int(ext[0].get("cx", 0)) / SLIDE_W
        h = int(ext[0].get("cy", 0)) / SLIDE_H
        if w * h > 0.25 or (w > 0.55 and h > 0.35):
            pics.append((x, y, w, h))
    return pics


def inspect_pptx(path: Path) -> None:
    print(f"\nPPTX: {path}")
    screenshot_candidates = []
    page_types = Counter()
    with zipfile.ZipFile(path) as zf:
        slides = _slide_files(zf)
        print(f"slides: {len(slides)}")
        for slide_no, name in enumerate(slides, 1):
            root = etree.fromstring(zf.read(name))
            texts = [t for t in root.xpath(".//a:t/text()", namespaces=NS) if t.strip()]
            text = " | ".join(texts)
            large = _large_pictures(root)
            if large and sum(len(t) for t in texts) < 30:
                screenshot_candidates.append(slide_no)
            if "典例讲练" in text:
                page_types["example-title"] += 1
            elif "知识精讲" in text:
                page_types["knowledge"] += 1
            elif "附页" in text:
                page_types["appendix-proof"] += 1
            elif "答案解析" in text:
                page_types["answer"] += 1
            elif "随堂练习" in text or "课后测" in text or "课堂巩固" in text:
                page_types["practice"] += 1
            print(
                f"{slide_no:03d}: chars={sum(len(t) for t in texts):4d} "
                f"large_pics={len(large):2d} text={text[:180]}"
            )

    print("\nLikely screenshot body slides:")
    print(",".join(map(str, screenshot_candidates)) if screenshot_candidates else "(none)")
    print("\nPage type hints:")
    for key, count in page_types.items():
        print(f"{key}: {count}")


def inspect_pdf(path: Path) -> None:
    try:
        import fitz
    except ImportError:
        print(f"\nPDF: {path}\nPyMuPDF unavailable; skipping.")
        return
    doc = fitz.open(path)
    print(f"\nPDF: {path}")
    print(f"pages: {doc.page_count}")
    for idx in range(min(8, doc.page_count)):
        text = doc[idx].get_text("text").replace("\n", " | ")
        print(f"page {idx + 1}: {text[:500]}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--docx", type=Path)
    parser.add_argument("--pptx", type=Path)
    parser.add_argument("--pdf", type=Path)
    args = parser.parse_args()

    if args.docx:
        inspect_docx(args.docx)
    if args.pptx:
        inspect_pptx(args.pptx)
    if args.pdf:
        inspect_pdf(args.pdf)


if __name__ == "__main__":
    main()

