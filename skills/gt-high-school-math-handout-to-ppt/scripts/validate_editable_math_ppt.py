#!/usr/bin/env python3
"""Validate editable high-school math PPT output.

The main gate is screenshot residue: instructional body pages should not be
large handout images with little editable text.
"""

from __future__ import annotations

import argparse
import re
import zipfile
from pathlib import Path

from lxml import etree


P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
NS = {"p": P_NS, "a": A_NS, "m": M_NS}
SLIDE_W = 9144000
SLIDE_H = 6858000


def slide_files(zf: zipfile.ZipFile) -> list[str]:
    return sorted(
        [name for name in zf.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", name)],
        key=lambda name: int(re.search(r"slide(\d+)", name).group(1)),
    )


def text_chars(root: etree._Element) -> int:
    return sum(len(t.strip()) for t in root.xpath(".//a:t/text()", namespaces=NS) if t.strip())


def text_join(root: etree._Element) -> str:
    return " ".join(t.strip() for t in root.xpath(".//a:t/text()", namespaces=NS) if t.strip())


def large_picture_area(root: etree._Element) -> float:
    max_area = 0.0
    for pic in root.xpath(".//p:pic", namespaces=NS):
        ext = pic.xpath(".//a:xfrm/a:ext", namespaces=NS)
        if not ext:
            continue
        w = int(ext[0].get("cx", 0)) / SLIDE_W
        h = int(ext[0].get("cy", 0)) / SLIDE_H
        max_area = max(max_area, w * h)
    return max_area


def validate_case_deck11(texts: list[str]) -> list[str]:
    warnings = []
    joined = "\n".join(texts)
    required = ["椭双性质精讲", "椭圆", "双曲线", "知识精讲", "典例讲练"]
    for item in required:
        if item not in joined:
            warnings.append(f"missing expected deck11 label: {item}")
    if any(item in joined for item in ["第12讲", "抛物线性质精讲"]):
        warnings.append("next-lesson/template page text appears in output; confirm scope")
    return warnings


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pptx", type=Path, required=True)
    parser.add_argument("--case", choices=["generic", "deck11"], default="generic")
    parser.add_argument("--fail-on-screenshot", action="store_true")
    args = parser.parse_args()

    warnings = []
    screenshot_like = []
    texts = []
    math_count = 0
    max_math_on_slide = 0

    with zipfile.ZipFile(args.pptx) as zf:
        slides = slide_files(zf)
        for slide_no, name in enumerate(slides, 1):
            root = etree.fromstring(zf.read(name))
            chars = text_chars(root)
            text = text_join(root)
            texts.append(text)
            slide_math = len(root.xpath(".//m:oMath", namespaces=NS))
            math_count += slide_math
            max_math_on_slide = max(max_math_on_slide, slide_math)
            area = large_picture_area(root)
            if area > 0.45 and chars < 30:
                screenshot_like.append(slide_no)

    print(f"slides: {len(texts)}")
    print(f"math objects: {math_count}")
    print(f"max math objects on one slide: {max_math_on_slide}")
    print(f"screenshot-like slides: {','.join(map(str, screenshot_like)) if screenshot_like else '(none)'}")

    if screenshot_like:
        warnings.append(
            "slides with large pictures and little editable text remain: "
            + ",".join(map(str, screenshot_like))
        )
    if math_count == 0:
        warnings.append("no native OMML math objects detected; verify formula fallback is intentional")
    if math_count > 300:
        warnings.append(
            f"performance risk: {math_count} native math objects exceeds the default budget of 300; "
            "use editable linear math text for dense derivations or prove the deck opens quickly"
        )
    if max_math_on_slide > 12:
        warnings.append(
            f"performance risk: one slide contains {max_math_on_slide} native math objects; split or use lighter formula rendering"
        )
    if args.case == "deck11":
        warnings.extend(validate_case_deck11(texts))

    if warnings:
        print("\nWARNINGS")
        for warning in warnings:
            print(f"- {warning}")
        if args.fail_on_screenshot and screenshot_like:
            raise SystemExit(2)
    else:
        print("\nNo editable-math structural warnings.")


if __name__ == "__main__":
    main()
