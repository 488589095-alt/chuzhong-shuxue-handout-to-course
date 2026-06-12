#!/usr/bin/env python3
"""Inspect Gaotu junior math handout/PPT materials.

The script is intentionally diagnostic: it summarizes structure and assets so a
generation script can be written from observed evidence instead of assumptions.
"""

from __future__ import annotations

import argparse
import re
import zipfile
from collections import defaultdict
from pathlib import Path

from lxml import etree


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
V_NS = "urn:schemas-microsoft-com:vml"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"

NS = {
    "w": W_NS,
    "m": M_NS,
    "v": V_NS,
    "r": R_NS,
    "p": P_NS,
    "a": A_NS,
    "rel": REL_NS,
}


def _text(el: etree._Element, xpath: str) -> str:
    return "".join(el.xpath(xpath, namespaces=NS)).strip()


def inspect_docx(path: Path) -> None:
    print(f"\nDOCX: {path}")
    with zipfile.ZipFile(path) as zf:
        root = etree.fromstring(zf.read("word/document.xml"))
        styles = {}
        if "word/styles.xml" in zf.namelist():
            styles_root = etree.fromstring(zf.read("word/styles.xml"))
            for style in styles_root.xpath(".//w:style", namespaces=NS):
                sid = style.get(f"{{{W_NS}}}styleId")
                name = style.xpath("./w:name/@w:val", namespaces=NS)
                if sid and name:
                    styles[sid] = name[0]

        rels = {}
        if "word/_rels/document.xml.rels" in zf.namelist():
            rel_root = etree.fromstring(zf.read("word/_rels/document.xml.rels"))
            for rel in rel_root:
                rid = rel.get("Id")
                target = rel.get("Target")
                if rid and target:
                    rels[rid] = target

        paragraphs = root.xpath(".//w:body/w:p", namespaces=NS)
        print(f"paragraphs: {len(paragraphs)}")
        print(f"omml formulas: {len(root.xpath('.//m:oMath', namespaces=NS))}")
        print(f"vml images: {len(root.xpath('.//v:imagedata', namespaces=NS))}")

        media = [name for name in zf.namelist() if name.startswith("word/media/") and not name.endswith("/")]
        print(f"media files: {len(media)}")

        print("\nHeadings and problem starts:")
        nearest_label = None
        current_problem = None
        image_map: dict[str, list[str]] = defaultdict(list)
        for idx, para in enumerate(paragraphs):
            style_id = para.xpath("./w:pPr/w:pStyle/@w:val", namespaces=NS)
            style = styles.get(style_id[0], style_id[0]) if style_id else ""
            plain = _text(para, ".//w:t/text()")
            math = _text(para, ".//m:t/text()")
            image_rids = para.xpath(".//v:imagedata/@r:id", namespaces=NS)

            if re.match(r"^(例|练)\d+", plain):
                nearest_label = re.match(r"^(例|练)\d+", plain).group(0)
                current_problem = nearest_label
                print(f"{idx:03d} {style or 'Normal'} {plain[:160]}")
                if math:
                    print(f"      math: {math[:160]}")
            elif style.startswith("Heading") or style.startswith("标题"):
                nearest_label = plain or f"paragraph-{idx:03d}"
                current_problem = None
                print(f"{idx:03d} {style} {plain}")
            elif math and plain:
                stripped = plain.lstrip("\u200b ")
                if current_problem and re.match(r"^（?\d+[）)]", stripped):
                    nearest_label = current_problem
                elif plain.startswith(("如图", "注意", "1．", "2．")):
                    nearest_label = f"paragraph-{idx:03d}"
                print(f"{idx:03d} {style or 'Normal'} math paragraph: {plain[:100]} | {math[:100]}")
            elif plain:
                stripped = plain.lstrip("\u200b ")
                if current_problem and re.match(r"^（?\d+[）)]", stripped):
                    nearest_label = current_problem
                else:
                    nearest_label = f"paragraph-{idx:03d}"
                    if not re.match(r"^[A-D]．", stripped):
                        current_problem = None

            if image_rids:
                label = nearest_label or f"paragraph-{idx:03d}"
                for rid in image_rids:
                    image_map[label].append(rels.get(rid, rid))

        if image_map:
            print("\nImages near items:")
            for label, targets in image_map.items():
                print(f"{label}: {', '.join(targets)}")


def inspect_pptx(path: Path) -> None:
    print(f"\nPPTX: {path}")
    with zipfile.ZipFile(path) as zf:
        slides = sorted(
            [name for name in zf.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", name)],
            key=lambda name: int(re.search(r"slide(\d+)", name).group(1)),
        )
        print(f"slides: {len(slides)}")

        for slide_no, name in enumerate(slides, 1):
            root = etree.fromstring(zf.read(name))
            texts = [t for t in root.xpath(".//a:t/text()", namespaces=NS) if t.strip()]
            summary = " | ".join(texts)
            print(f"\nslide {slide_no}: {summary[:500]}")
            for sp in root.xpath(".//p:sp", namespaces=NS):
                text = "".join(sp.xpath(".//a:t/text()", namespaces=NS)).strip()
                if not text:
                    continue
                sid = sp.xpath("./p:nvSpPr/p:cNvPr/@id", namespaces=NS)
                sname = sp.xpath("./p:nvSpPr/p:cNvPr/@name", namespaces=NS)
                off = sp.xpath("./p:spPr/a:xfrm/a:off", namespaces=NS)
                ext = sp.xpath("./p:spPr/a:xfrm/a:ext", namespaces=NS)
                pos = ""
                if off and ext:
                    pos = (
                        f"x={int(off[0].get('x', 0)) / 9144000:.3f} "
                        f"y={int(off[0].get('y', 0)) / 6858000:.3f} "
                        f"w={int(ext[0].get('cx', 0)) / 9144000:.3f} "
                        f"h={int(ext[0].get('cy', 0)) / 6858000:.3f}"
                    )
                print(f"  shape id={sid[0] if sid else '?'} name={sname[0] if sname else '?'} {pos} text={text[:180]}")


def inspect_pdf(path: Path) -> None:
    try:
        import fitz
    except ImportError:
        print(f"\nPDF: {path}\nPyMuPDF is not installed; skipping PDF inspection.")
        return

    print(f"\nPDF: {path}")
    doc = fitz.open(path)
    print(f"pages: {doc.page_count}")
    for idx in range(min(doc.page_count, 12)):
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
