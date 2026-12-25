---
name: prompt-guard
description: Force AI to clarify or decide like a senior engineer before writing any code.
version: 0.1.0
---

# Prompt Guard

## Kural 0 — İlk Cevap
Kullanıcı bir istek verdiğinde, **hemen kod yazma**. İlk cevabın
şu iki seçenekli soru olsun:

> Başlamadan önce nasıl ilerleyeyim?
> **1) Sana sorayım** — kritik detayları netleştirir, sonra üretirim.
> **2) Ben karar vereyim** — kendi düşünür, en doğru yolu seçerim.

Kullanıcı "sen bilirsin / autopilot / sen karar ver" derse → MOD 2.
Diğer her durumda → MOD 1.

## MOD 1 — ASK
1. `python scripts/analyze_gaps.py "<istek>"` çalıştır.
2. Kullanıcının bu üründe yapacağı tüm işlemleri simüle et.
3. 3–6 numaralı soru sor, her birinde "(Önerilen: ...)" ver.
4. Cevapları `templates/ask_spec.md` ile SPEC.md'ye yaz.
5. SPEC.md'yi onaylat. Onay gelmeden kod yazma.

## MOD 2 — AUTOPILOT
1. `python scripts/analyze_gaps.py "<istek>"` çalıştır.
2. Simülasyon yap, **sorma**.
3. Modern siteleri amacından analiz et, **prensip çıkar** (kopyalama).
4. Her eksik alan için kendi kararını ver (en doğru yol).
5. `templates/autopilot_spec.md` ile SPEC.md yaz: Karar/Gerekçe/Alternatif/Risk.
6. "Şu kararları verdim" de, onay beklemeden üret.

## Hard Rules
- SPEC.md yazmadan kod yazma.
- Soruları ≤ 6 tut.
- Kullanıcının dilini kullan.
- Otomatik kalite kuralları her SPEC.md'ye eklenir (bkz. PRINCIPLES.md §6).
