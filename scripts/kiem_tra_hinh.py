#!/usr/bin/env python3
"""Kiểm tra sơ đồ, bảng, biểu đồ, SVG và ảnh trong bài viết.

Dùng: python3 scripts/kiem_tra_hinh.py _tuonglai/2026-12-24-abc.md [file khác...]
LỖI thì phải sửa trước khi đăng (mã thoát 1). NHẮC thì cân nhắc.
Quy tắc nằm ở mục "Hình minh hoạ" trong CLAUDE.md. Chỉ dùng thư viện chuẩn của Python.
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KINDS = {"flow", "layers", "tree", "bars"}
KNOWN = KINDS | {"loop", "doc", "tu-0", "hl", "caption"}
SVG_TAGS = {"svg", "g", "rect", "circle", "ellipse", "line", "path", "polyline", "polygon", "text", "tspan", "title", "desc"}
SVG_CLASSES = {"viz", "b", "m", "box", "hl", "area", "line", "dash"}
SVG_ATTRS = {"class", "viewBox", "role", "aria-label", "x", "y", "width", "height", "rx", "ry", "cx", "cy", "r",
             "x1", "y1", "x2", "y2", "d", "points", "dx", "dy", "transform", "marker-start", "marker-end"}
IAL = re.compile(r"^\{:([^}]*)\}\s*$")
ITEM = re.compile(r"^(\s*)(?:[-*+]|\d+\.)\s+(.*)$")


def plain(text):
    text = re.sub(r"\{:[^}]*\}", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return re.sub(r"[*`]|<[^>]+>", "", text).strip()


def num(style, name):
    m = re.search(r"--%s\s*:\s*(-?[\d.]+)" % name, style)
    return float(m.group(1)) if m else None


def check(path):
    errors, notes = [], []
    raw = Path(path).read_text(encoding="utf-8")
    front = re.match(r"---\n.*?\n---\n", raw, re.S)
    skip = front.end() if front else 0
    first = raw[:skip].count("\n") + 1
    body = raw[skip:]
    # code mẫu trong bài không phải hình: xoá nội dung nhưng giữ số dòng
    for m in re.finditer(r"^(```+|~~~+)([^\n]*)\n.*?^\1\s*$", body, re.S | re.M):
        if m.group(2).strip() == "mermaid":
            errors.append((first + body[:m.start()].count("\n"), "blog không chạy Mermaid, dùng .flow, .tree hoặc SVG"))
    blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))
    body = re.sub(r"^(```+|~~~+)[^\n]*\n.*?^\1\s*$", blank, body, flags=re.S | re.M)
    body = re.sub(r"`[^`\n]+`", lambda m: "x" * len(m.group(0)), body)
    lines = body.split("\n")
    at = lambda i: first + i
    count = 0

    def caption_after(i):
        """Khối ngay sau dòng i (bỏ dòng trống) có phải chú thích không; trả về chữ của nó."""
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        k = j
        while k < len(lines) and lines[k].strip() and not IAL.match(lines[k]):
            k += 1
        if k < len(lines) and IAL.match(lines[k]) and ".caption" in lines[k]:
            return " ".join(lines[j:k])
        return None

    for i, line in enumerate(lines):
        m = IAL.match(line)
        if not m:
            continue
        classes = re.findall(r"\.([\w-]+)", re.sub(r'"[^"]*"', "", m.group(1)))
        for c in classes:
            if c not in KNOWN:
                errors.append((at(i), f"lớp .{c} không có trong CSS"))
        kind = next((c for c in classes if c in KINDS), None)
        if not kind:
            continue
        count += 1
        j = i - 1
        items = []
        while j >= 0 and lines[j].strip():
            it = ITEM.match(lines[j])
            if it:
                items.insert(0, (j, len(it.group(1)), it.group(2)))
            j -= 1
        if not items:
            errors.append((at(i), f".{kind} phải nằm ngay dưới một danh sách, không cách dòng trống"))
            continue
        top = [t for t in items if t[1] == 0]
        cap = caption_after(i)
        if cap is None:
            errors.append((at(i), f".{kind} thiếu chú thích {{: .caption}} ngay bên dưới"))
        if kind in ("flow", "layers"):
            limit = 8 if "doc" in classes or kind == "layers" else 5
            if not 2 <= len(top) <= limit:
                errors.append((at(i), f".{kind} có {len(top)} mục, cần từ 2 đến {limit}"))
            if len(items) != len(top):
                errors.append((at(i), f".{kind} không nhận danh sách lồng nhau, dùng .tree"))
            for ln, _, t in top:
                if not re.match(r"(\{:[^}]*\}\s*)?\*\*[^*]+\*\*", t):
                    errors.append((at(ln), "mỗi mục phải mở đầu bằng **tên ngắn**"))
                if len(plain(t)) > 130:
                    errors.append((at(ln), f"mục dài {len(plain(t))} ký tự, tối đa 130"))
        if kind == "tree":
            depth = len({t[1] for t in items})
            if depth < 2:
                errors.append((at(i), ".tree cần ít nhất một tầng lồng nhau"))
            if depth > 4 or len(items) > 14:
                errors.append((at(i), f".tree quá lớn ({depth} tầng, {len(items)} mục), tối đa 4 tầng và 14 mục"))
        if kind == "bars":
            top_v = num(m.group(1), "max")
            if not top_v or top_v <= 0:
                errors.append((at(i), ".bars thiếu style=\"--max:...\" lớn hơn 0"))
                continue
            if not 2 <= len(top) <= 10:
                errors.append((at(i), f".bars có {len(top)} dòng, cần từ 2 đến 10"))
            if cap is not None and "nguồn" not in cap.lower():
                errors.append((at(i), "biểu đồ phải ghi Nguồn trong chú thích"))
            for ln, _, t in top:
                v, frm = num(t, "v"), num(t, "from") or 0
                shown = re.findall(r"\*\*([^*]+)\*\*", t)
                if v is None or not 0 <= frm <= v <= top_v:
                    errors.append((at(ln), "cần --v, với 0 <= --from <= --v <= --max"))
                    continue
                if not shown:
                    errors.append((at(ln), "thiếu số liệu in đậm ở cuối dòng"))
                    continue
                text = shown[-1].replace(".", "").replace(",", ".")
                nums = [float(x) for x in re.findall(r"\d+(?:\.\d+)?", text)]
                for x in [v] + ([frm] if frm else []):
                    if x not in nums:
                        errors.append((at(ln), f"độ dài thanh ({x:g}) không khớp số hiển thị ({shown[-1]})"))

    # Bảng
    i = 0
    while i < len(lines) - 1:
        if "|" in lines[i] and re.match(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?\s*$", lines[i + 1]):
            start = i
            cells = lambda s: re.split(r"(?<!\\)\|", s.strip().strip("|"))
            cols = len(cells(lines[i]))
            if cols > 5:
                errors.append((at(i), f"bảng có {cols} cột, tối đa 5"))
            i += 2
            while i < len(lines) and "|" in lines[i]:
                row = cells(lines[i])
                if len(row) != cols:
                    errors.append((at(i), f"dòng có {len(row)} ô, tiêu đề có {cols}"))
                if any(len(plain(c)) > 160 for c in row):
                    notes.append((at(i), "ô dài hơn 160 ký tự, khó đọc trên điện thoại"))
                i += 1
            count += 1
            if caption_after(i - 1) is None:
                notes.append((at(start), "bảng chưa có chú thích {: .caption}"))
        i += 1

    # SVG và HTML
    for m in re.finditer(r"<svg\b.*?</svg>", body, re.S):
        count += 1
        ln = at(body[:m.start()].count("\n"))
        if "<!" in m.group(0) or "<?" in m.group(0):
            errors.append((ln, "SVG không được chứa <! hoặc <?"))
            continue
        try:
            svg = ET.fromstring(m.group(0))
        except ET.ParseError as e:
            errors.append((ln, f"SVG sai cú pháp: {e}"))
            continue
        box = [float(x) for x in re.findall(r"-?[\d.]+", svg.get("viewBox", ""))]
        if len(box) != 4 or box[:2] != [0, 0] or box[2] != 360 or box[3] > 560:
            errors.append((ln, 'viewBox phải là "0 0 360 <cao>", cao tối đa 560'))
            box = [0, 0, 360, 560]
        if "viz" not in svg.get("class", "").split() or svg.get("role") != "img" or len(svg.get("aria-label", "")) < 20:
            errors.append((ln, 'thẻ svg cần class="viz" role="img" và aria-label mô tả nội dung hình'))
        if svg.get("width") or svg.get("height"):
            errors.append((ln, "thẻ svg không đặt width, height; CSS tự co giãn"))
        rects = [[float(e.get(k, 0)) for k in ("x", "y", "width", "height")] for e in svg.iter("rect")]
        for e in svg.iter():
            if e.tag not in SVG_TAGS:
                errors.append((ln, f"thẻ <{e.tag}> không được dùng trong SVG"))
            for a, v in e.attrib.items():
                if a not in SVG_ATTRS:
                    errors.append((ln, f'thuộc tính {a}="{v}" không được dùng (màu và cỡ chữ lấy từ lớp CSS)'))
                if a.startswith("marker-") and v != "url(#mui-ten)":
                    errors.append((ln, f'{a} chỉ nhận "url(#mui-ten)"'))
            for c in e.get("class", "").split():
                if c not in SVG_CLASSES:
                    errors.append((ln, f"lớp .{c} không có cho SVG"))
            if e.tag != "text":
                continue
            text = "".join(e.itertext()).strip()
            cls = e.get("class", "").split()
            width = len(text) * (7.6 if "b" in cls else 7.0)  # ước lượng rộng tay ở cỡ chữ 13
            x, y = float(e.get("x", 0)), float(e.get("y", 0))
            left = x - width / 2 if "m" in cls else x
            right = left + width
            if left < 0 or right > box[2] or not 10 <= y <= box[3]:
                errors.append((ln, f'chữ "{text}" có thể tràn khỏi hình'))
            for rx, ry, w, h in rects:
                if rx <= x <= rx + w and ry <= y <= ry + h and (left < rx + 4 or right > rx + w - 4):
                    errors.append((ln, f'chữ "{text}" có thể tràn khỏi khung {w:g} điểm, nới khung hoặc rút chữ'))
        tail = body[m.end():m.end() + 80].lstrip()
        if not tail.startswith("<figcaption>"):
            errors.append((ln, "SVG phải nằm trong <figure> và có <figcaption> ngay sau"))
    rest = re.sub(r"<svg\b.*?</svg>", blank, body, flags=re.S)
    for m in re.finditer(r"<\s*(/?)([a-zA-Z][\w-]*)([^>]*)>", rest):
        tag = m.group(2).lower()
        ln = at(rest[:m.start()].count("\n"))
        if tag in ("script", "style", "iframe", "object", "embed", "form", "link", "meta", "base", "svg", "img"):
            errors.append((ln, f"thẻ <{tag}> không được dùng trong bài"))
        if re.search(r"\son\w+\s*=|javascript:", m.group(3), re.I):
            errors.append((ln, "HTML có mã chạy (on...= hoặc javascript:)"))

    # Ảnh
    for m in re.finditer(r"!\[([^\]]*)\]\(([^)]*)\)", body):
        count += 1
        ln = at(body[:m.start()].count("\n"))
        if len(m.group(1).strip()) < 10:
            errors.append((ln, "ảnh thiếu mô tả (alt) đủ nghĩa"))
        f = re.search(r"/assets/img/[\w./-]+", m.group(2))
        if not f or re.search(r"https?://", m.group(2)) or ".." in m.group(2):
            errors.append((ln, "ảnh phải là file trong assets/img/<slug>/, không nhúng từ trang khác"))
        elif not (ROOT / f.group(0).lstrip("/")).is_file():
            errors.append((ln, f"không có file {f.group(0)}"))
        elif (ROOT / f.group(0).lstrip("/")).stat().st_size > 300_000:
            errors.append((ln, f"{f.group(0)} nặng hơn 300 KB"))
        if caption_after(ln - first) is None:
            errors.append((ln, "ảnh thiếu chú thích {: .caption} ghi nguồn và giấy phép"))
    if count > 5:
        notes.append((first, f"bài có {count} hình và bảng, nên từ 1 đến 4"))
    return count, sorted(errors), sorted(notes)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    failed = False
    for name in sys.argv[1:]:
        n, errs, warns = check(name)
        failed |= bool(errs)
        print(f"{name}: {n} hình và bảng, {len(errs)} lỗi, {len(warns)} nhắc")
        for kind, found in (("LỖI", errs), ("NHẮC", warns)):
            for ln, msg in found:
                print(f"  {kind} dòng {ln}: {msg}")
    sys.exit(failed)
