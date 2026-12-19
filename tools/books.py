#!/usr/bin/env python3
"""فهرس كتب الترم الثاني — يقرأ الرقم الحقيقي من الملف نفسه.

كل مرة كتاب جديد يوصل: حطّه في files/term2/ بنفس الاسم، وشغّل السكربت ده.
بيكتب books-meta.json اللي صفحة المكتبة بتقرأ منه عدد الصفحات.
"""
import hashlib
import json
import os
import subprocess
import sys

# مسار جديد لكتاب اتصلح: المفتاح اسم المسار القديم، والقيمة المسار الجديد
# (مالك واحد لكل مسار: بننشر مسار جديد بدل ما نكتب فوق ملف شغال)
# المسار العادي هو اللي الكارت بيشاور عليه دايمًا؛ مسار الـmd5 أرشيف بس.
OVERRIDES = {}

RAW = "https://raw.githubusercontent.com/basemhreaz-cloud/sav-archive-9f4c2/main/"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOKS = [
    ("p1-book.pdf", "أولى ابتدائي", "Grade 1"),
    ("p2-book.pdf", "تانية ابتدائي", "Grade 2"),
    ("p3-book.pdf", "تالتة ابتدائي", "Grade 3"),
    ("p4-book.pdf", "رابعة ابتدائي", "Grade 4"),
    ("p5-book.pdf", "خامسة ابتدائي", "Grade 5"),
    ("p6-book.pdf", "سادسة ابتدائي", "Grade 6"),
    ("p6-book-2.pdf", "سادسة ابتدائي — الترم الثاني", "Grade 6 — Term 2"),
]


def digest(path):
    md5 = hashlib.md5()
    sha = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            md5.update(chunk)
            sha.update(chunk)
    return md5.hexdigest(), sha.hexdigest()


def pages(path):
    out = subprocess.run(["pdfinfo", path], capture_output=True, text=True).stdout
    for line in out.splitlines():
        if line.startswith("Pages:"):
            return int(line.split(":", 1)[1].strip())
    return None


COVERS = [
    ("cover-p1.pdf", "أولى ابتدائي", "Grade 1"),
    ("cover-p2.pdf", "تانية ابتدائي", "Grade 2"),
    ("cover-p3.pdf", "تالتة ابتدائي", "Grade 3"),
    ("cover-p4.pdf", "رابعة ابتدائي", "Grade 4"),
    ("cover-p5.pdf", "خامسة ابتدائي", "Grade 5"),
    ("cover-p6.pdf", "سادسة ابتدائي", "Grade 6"),
]


def main():
    meta = {"generated": None, "books": [], "covers": [], "index": []}
    for name, ar, en in BOOKS:
        rel = OVERRIDES.get(name, "files/term2/" + name)
        path = os.path.join(ROOT, rel)
        entry = {"file": rel, "name_ar": ar, "name_en": en, "present": os.path.exists(path)}
        if name in OVERRIDES:
            entry["alias"] = name
            entry["url"] = RAW + rel
        if entry["present"]:
            entry["bytes"] = os.path.getsize(path)
            entry["pages"] = pages(path)
            entry["md5"], entry["sha256"] = digest(path)
        meta["books"].append(entry)
    for name, ar, en in COVERS:
        rel = "files/term2/" + name
        path = os.path.join(ROOT, rel)
        entry = {"file": rel, "name_ar": ar, "name_en": en, "present": os.path.exists(path)}
        if entry["present"]:
            entry["bytes"] = os.path.getsize(path)
            entry["pages"] = pages(path)
            entry["md5"], entry["sha256"] = digest(path)
        meta["covers"].append(entry)
    # كل ملف PDF في files/ — الأرقام اللي بتظهر على الصفحة بتتقرا من هنا
    for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, "files")):
        dirnames.sort()
        for name in sorted(filenames):
            if not name.lower().endswith(".pdf"):
                continue
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
            meta["index"].append({
                "file": rel,
                "present": True,
                "bytes": os.path.getsize(path),
                "pages": pages(path),
            })
    out = os.path.join(ROOT, "books-meta.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    for b in meta["books"] + meta["covers"]:
        print(b["file"], b.get("pages"), "صفحة ·", b.get("bytes"), "بايت ·", (b.get("md5") or "")[:12])
    print("index:", len(meta["index"]), "pdf files")


if __name__ == "__main__":
    main()
