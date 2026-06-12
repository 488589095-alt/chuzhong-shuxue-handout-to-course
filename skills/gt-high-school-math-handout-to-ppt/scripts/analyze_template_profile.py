#!/usr/bin/env python3
"""Create a reusable profile for a high-school math PPT template/reference deck."""

from __future__ import annotations

import argparse
import json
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


def classify(text: str, slide_no: int) -> str:
    if slide_no == 1:
        return "cover"
    if "典例讲练" in text:
        return "example-title"
    if "知识精讲" in text or "方法与技巧" in text:
        return "knowledge"
    if "附页" in text:
        return "appendix-proof"
    if "答案解析" in text:
        return "answer"
    if "随堂练习" in text or "课后测" in text or "课堂巩固" in text:
        return "practice"
    if "考点" in text:
        return "point-divider"
    if "模块" in text or "Part" in text:
        return "module-divider"
    if "下节课" in text or "模块图标设计" in text or "校训素材" in text:
        return "template-material"
    return "content"


def large_picture_bounds(root: etree._Element) -> list[dict]:
    out = []
    for pic in root.xpath(".//p:pic", namespaces=NS):
        off = pic.xpath(".//a:xfrm/a:off", namespaces=NS)
        ext = pic.xpath(".//a:xfrm/a:ext", namespaces=NS)
        if not off or not ext:
            continue
        x = int(off[0].get("x", 0))
        y = int(off[0].get("y", 0))
        w = int(ext[0].get("cx", 0))
        h = int(ext[0].get("cy", 0))
        area = (w / SLIDE_W) * (h / SLIDE_H)
        if area > 0.22 or (w / SLIDE_W > 0.55 and h / SLIDE_H > 0.30):
            out.append({"x": x, "y": y, "w": w, "h": h, "area": round(area, 3)})
    return out


def text_shapes(root: etree._Element) -> list[dict]:
    shapes = []
    for sp in root.xpath(".//p:sp", namespaces=NS):
        text = "".join(sp.xpath(".//a:t/text()", namespaces=NS)).strip()
        if not text:
            continue
        off = sp.xpath("./p:spPr/a:xfrm/a:off", namespaces=NS)
        ext = sp.xpath("./p:spPr/a:xfrm/a:ext", namespaces=NS)
        bbox = {}
        if off and ext:
            bbox = {
                "x": int(off[0].get("x", 0)),
                "y": int(off[0].get("y", 0)),
                "w": int(ext[0].get("cx", 0)),
                "h": int(ext[0].get("cy", 0)),
            }
        sid = sp.xpath("./p:nvSpPr/p:cNvPr/@id", namespaces=NS)
        name = sp.xpath("./p:nvSpPr/p:cNvPr/@name", namespaces=NS)
        shapes.append({"id": sid[0] if sid else "", "name": name[0] if name else "", "text": text[:120], **bbox})
    return shapes


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pptx", type=Path, required=True)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()

    profile = {"pptx": str(args.pptx), "slides": []}
    with zipfile.ZipFile(args.pptx) as zf:
        for slide_no, name in enumerate(slide_files(zf), 1):
            root = etree.fromstring(zf.read(name))
            texts = [t.strip() for t in root.xpath(".//a:t/text()", namespaces=NS) if t.strip()]
            joined = " | ".join(texts)
            large = large_picture_bounds(root)
            text_count = sum(len(t) for t in texts)
            page_type = classify(joined, slide_no)
            screenshot_candidate = bool(large and text_count < 55 and page_type not in {"cover", "template-material"})
            body_region = large[0] if large else None
            profile["slides"].append(
                {
                    "slide": slide_no,
                    "type": page_type,
                    "text_chars": text_count,
                    "text": joined[:220],
                    "large_pictures": large,
                    "screenshot_candidate": screenshot_candidate,
                    "body_region": body_region,
                    "text_shapes": text_shapes(root)[:12],
                }
            )

    if args.out:
        args.out.write_text(json.dumps(profile, ensure_ascii=False, indent=2))
    print(json.dumps({
        "slides": len(profile["slides"]),
        "screenshot_candidates": [s["slide"] for s in profile["slides"] if s["screenshot_candidate"]],
        "types": {t: sum(1 for s in profile["slides"] if s["type"] == t) for t in sorted({s["type"] for s in profile["slides"]})},
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

