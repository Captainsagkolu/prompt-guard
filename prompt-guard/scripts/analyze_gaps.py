#!/usr/bin/env python3
"""Prompt Guard — Gap Analyzer (LLM'siz)."""
import json, re, sys
from pathlib import Path

DOMAINS_DIR = Path(__file__).parent / "domains"

KEYWORDS = {
    "web_app":       ["web","site","sayfa","uygulama","app","form","panel","dashboard","arayüz","ui"],
    "data_analysis": ["analiz","rapor","veri","csv","excel","istatistik","chart","grafik"],
    "content":       ["yazı","blog","makale","metin","içerik","senaryo","post","copy"],
    "automation":    ["otomasyon","script","bot","cron","otomatik","workflow","pipeline"],
    "game_dev":      ["oyun", "game", "unity", "godot", "unreal", "phaser","sprite", "seviye", "level", "fps", "rpg", "2d", "3d","multiplayer", "skor", "score"],
    }

def classify(text):
    t = text.lower()
    scores = {k: sum(1 for w in ws if re.search(rf"\b{re.escape(w)}", t))
              for k, ws in KEYWORDS.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "other"

def load_domain(name):
    p = DOMAINS_DIR / f"{name}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}

def detect_gaps(text, domain):
    t = text.lower()
    missing = []
    for f in domain.get("critical_fields", []):
        if not any(re.search(p, t) for p in f.get("detect", [])):
            missing.append(f)
    return missing

def main():
    if len(sys.argv) < 2:
        print('Kullanım: analyze_gaps.py "<istek>"'); sys.exit(1)
    req = " ".join(sys.argv[1:])
    domain_name = classify(req)
    gaps = detect_gaps(req, load_domain(domain_name))
    print(f"# Domain: {domain_name}")
    print(f"# Eksik alan sayısı: {len(gaps)}\n")
    if not gaps:
        print("Tüm kritik alanlar belirtilmiş."); return
    for i, g in enumerate(gaps[:6], 1):
        print(f"{i}. {g['question']}")
        if g.get("default"):
            print(f"   (Önerilen: {g['default']})")
    if len(gaps) > 6:
        print(f"\n(+{len(gaps)-6} ek alan SPEC.md'de otomatik doldurulacak)")

if __name__ == "__main__":
    main()
