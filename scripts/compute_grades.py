#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# scripts/compute_grades.py
import re, yaml, pathlib, math

ROOT = pathlib.Path(__file__).resolve().parents[1]
for idx in ROOT.glob("students/*/index.qmd"):
    grades_dir = idx.parent / "grades"
    if not grades_dir.exists(): 
        continue
    total_w, total = 0.0, 0.0
    for g in sorted(grades_dir.glob("*.qmd")):
        txt = g.read_text(encoding="utf-8")
        m = re.match(r"^---\s*(.*?)\s*---", txt, re.S)
        if not m: 
            continue
        meta = yaml.safe_load(m.group(1)) or {}
        w = float(meta.get("weight", 0) or 0)
        gr = float(meta.get("grade", 0) or 0)
        total_w += w
        total += w * gr
    avg = total / total_w if total_w > 0 else None

    # update student.avg and student.final in index.qmd front matter
    txt = idx.read_text(encoding="utf-8")
    m = re.match(r"^---\s*(.*?)\s*---\s*", txt, re.S)
    if not m: 
        continue
    fm = yaml.safe_load(m.group(1)) or {}
    student = fm.get("student", {})
    if avg is not None:
        student["avg"] = round(avg, 2)
        student["final"] = round(avg, 2)  # or set to your specific 'Finala'
    fm["student"] = student
    new = f"---\n{yaml.safe_dump(fm, sort_keys=False)}---\n" + txt[m.end():]
    idx.write_text(new, encoding="utf-8")
