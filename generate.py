# -*- coding: utf-8 -*-
import json
from data import COURSE, MINI_COURSES, MFR, INSTRUCTIONS, INVENTORY_TEXT

def embed(vid):
    return f"kinescope.io/embed/{vid}"

def embed_url(vid):
    return f"https://kinescope.io/embed/{vid}"

# ---------- Count videos ----------
total = 0
for wk, items in COURSE.items():
    total += len(items)
for name, val in MINI_COURSES.items():
    if isinstance(val, dict):
        for sub, items in val.items():
            total += len(items)
    else:
        total += len(val)
total += len(MFR)
total += len(INSTRUCTIONS)

print(f"TOTAL VIDEOS: {total}")

# ---------- Build text file ----------
lines = []
lines.append("=" * 70)
lines.append("MEDVE.DIVA — Курс «Питание и тренировки»")
lines.append("Полный список всех видео и материалов из личного кабинета")
lines.append("=" * 70)
lines.append("")
lines.append(f"Всего видео собрано: {total}")
lines.append("")

lines.append("#" * 70)
lines.append("# ОСНОВНОЙ КУРС — ПО НЕДЕЛЯМ И ДНЯМ")
lines.append("#" * 70)
for week, items in COURSE.items():
    lines.append("")
    lines.append(f"--- {week} ---")
    for day, title, vid in items:
        lines.append(f"[{day}] {title}")
        lines.append(f"    {embed(vid)}")

lines.append("")
lines.append("#" * 70)
lines.append("# МИНИ-КУРСЫ (Дополнительные материалы)")
lines.append("#" * 70)
for name, val in MINI_COURSES.items():
    lines.append("")
    lines.append(f"=== {name} ===")
    if isinstance(val, dict):
        for sub, items in val.items():
            lines.append(f"  -- {sub} --")
            for title, vid in items:
                lines.append(f"  {title}")
                lines.append(f"      {embed(vid)}")
    else:
        for title, vid in val:
            lines.append(f"  {title}")
            lines.append(f"      {embed(vid)}")

lines.append("")
lines.append("#" * 70)
lines.append("# МФР")
lines.append("#" * 70)
for title, vid in MFR:
    lines.append(f"  {title}")
    lines.append(f"      {embed(vid)}")

lines.append("")
lines.append("#" * 70)
lines.append("# ОБЯЗАТЕЛЬНО К ПРОСМОТРУ (обучающие / инструктаж)")
lines.append("#" * 70)
for title, vid in INSTRUCTIONS:
    lines.append(f"  {title}")
    lines.append(f"      {embed(vid)}")

lines.append("")
lines.append("#" * 70)
lines.append("# ТЕКСТОВЫЕ МАТЕРИАЛЫ")
lines.append("#" * 70)
lines.append("")
lines.append(INVENTORY_TEXT)

lines.append("")
lines.append("#" * 70)
lines.append("# ДРУГОЕ (НЕ ВКЛЮЧЕНО)")
lines.append("#" * 70)
lines.append("""
Курс «Интенсив» (lk.medvediva.ru/medvediva/intensiv) — на момент сбора данных
продажи закрыты, старт продаж заявлен на 22 декабря. Доступа к видео нет,
это отдельный платный продукт, не входящий в текущий курс "Питание и тренировки".
""")

with open("материалы.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print("materialy.txt written, lines:", len(lines))

exec(open("html_build.py",encoding="utf-8").read())
