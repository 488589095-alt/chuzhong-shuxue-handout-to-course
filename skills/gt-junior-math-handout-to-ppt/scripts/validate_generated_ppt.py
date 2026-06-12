#!/usr/bin/env python3
"""Validate generated Gaotu junior math PPT structure."""

from __future__ import annotations

import argparse
import re
import zipfile
from pathlib import Path

from lxml import etree


P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS = {"p": P_NS, "a": A_NS}
SLIDE_W = 9144000
SLIDE_H = 6858000


def slide_files(zf: zipfile.ZipFile) -> list[str]:
    return sorted(
        [name for name in zf.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", name)],
        key=lambda name: int(re.search(r"slide(\d+)", name).group(1)),
    )


def slide_text(root: etree._Element) -> str:
    return "".join(root.xpath(".//a:t/text()", namespaces=NS))


def number_box_texts(root: etree._Element) -> list[str]:
    nums = []
    for sp in root.xpath(".//p:sp", namespaces=NS):
        text = "".join(sp.xpath(".//a:t/text()", namespaces=NS)).strip()
        if not re.fullmatch(r"\d{2}", text):
            continue
        off = sp.xpath("./p:spPr/a:xfrm/a:off", namespaces=NS)
        ext = sp.xpath("./p:spPr/a:xfrm/a:ext", namespaces=NS)
        if not off or not ext:
            nums.append(text)
            continue
        x = int(off[0].get("x", 0)) / SLIDE_W
        y = int(off[0].get("y", 0)) / SLIDE_H
        if x < 0.12 and y < 0.16:
            nums.append(text)
    return nums


def full_page_picture_warnings(root: etree._Element, slide_no: int) -> list[str]:
    warnings = []
    text = slide_text(root).strip()
    for pic in root.xpath(".//p:pic", namespaces=NS):
        off = pic.xpath(".//a:xfrm/a:off", namespaces=NS)
        ext = pic.xpath(".//a:xfrm/a:ext", namespaces=NS)
        if not off or not ext:
            continue
        w = int(ext[0].get("cx", 0)) / SLIDE_W
        h = int(ext[0].get("cy", 0)) / SLIDE_H
        if w > 0.85 and h > 0.85 and len(text) < 8:
            warnings.append(
                f"slide {slide_no}: large picture covers {w:.2f}x{h:.2f} with little editable text; "
                "confirm it is not a full-page handout screenshot"
            )
    return warnings


def validate_deck7(texts: list[str], nums: list[str]) -> list[str]:
    warnings = []
    expected_nums = ["01", "02", "03", "03", "04", "04", "05", "06", "06", "07", "07"]
    if nums != expected_nums:
        warnings.append(f"example number sequence differs from deck7 specimen: {nums}")

    joined = "\n".join(texts)
    required = ["动如脱兔", "特殊三角形存在性", "平行四边形存在性", "知识导航", "本节课结束"]
    for item in required:
        if item not in joined:
            warnings.append(f"missing required text: {item}")

    excluded = ["课后练习", "考情分析"]
    for item in excluded:
        if item in joined:
            warnings.append(f"contains reference-excluded section: {item}")

    if len(texts) != 19:
        warnings.append(f"deck7 specimen expects 19 slides, found {len(texts)}")

    return warnings


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pptx", type=Path, required=True)
    parser.add_argument("--case", choices=["generic", "deck7"], default="generic")
    args = parser.parse_args()

    warnings = []
    texts = []
    nums = []

    with zipfile.ZipFile(args.pptx) as zf:
        slides = slide_files(zf)
        for slide_no, name in enumerate(slides, 1):
            root = etree.fromstring(zf.read(name))
            text = slide_text(root)
            texts.append(text)
            nums.extend(number_box_texts(root))
            warnings.extend(full_page_picture_warnings(root, slide_no))

    print(f"slides: {len(texts)}")
    print(f"example number boxes: {','.join(nums) if nums else '(none)'}")

    if args.case == "deck7":
        warnings.extend(validate_deck7(texts, nums))

    if warnings:
        print("\nWARNINGS")
        for item in warnings:
            print(f"- {item}")
    else:
        print("\nNo structural warnings.")


if __name__ == "__main__":
    main()
