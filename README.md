[README.md](https://github.com/user-attachments/files/36845377/README.md)
# Prompt-Guard

> Make your AI **ask before it codes** — or **decide like a senior engineer**.

LLMs jump straight to code. Prompt-Guard puts a `SPEC.md` gate between
thought and code. Two modes: ASK (questions) or AUTOPILOT (AI decides).

## Before / After

**Without:**
> "Randevu sayfası yap" → random HTML → 10 rounds of "şunu da ekle"

**ASK mode:**
> 4 questions → SPEC.md → confirm → build once

**AUTOPILOT mode:**
> simulate flows → analyze modern principles → 8 decisions with
> Karar/Gerekçe/Risk → SPEC.md → build once

## Quick Start

- **Claude Code / Cursor / Codex**: copy `SKILL.md` (or `platforms/*`) to project root
- **ChatGPT / Gemini**: paste `platforms/chatgpt/instructions.md` to custom instructions
- **Optional**: `python scripts/analyze_gaps.py "Bana randevu sayfası yap"`

No API keys. No LLM inside scripts.

## Examples
- `examples/appointment-ask/SPEC.md`
- `examples/appointment-autopilot/SPEC.md`

## Works with
Claude · Claude Code · Cursor · ChatGPT · Gemini · Codex · Copilot

## License
MIT

---

## 🇹🇷 Türkçe

**Prompt-Guard**, yapay zekâyı kod yazmadan önce **sordurur** ya da
**kıdemli mühendis gibi karar verdirir**. Her iki modda da araya
`SPEC.md` kapısı koyar.

### İki Mod
1. **Sana sorayım** — 3-6 kritik soru
2. **Ben karar vereyim** — simülasyon + prensip çıkarımı + 8 detay kararı
   (Karar/Gerekçe/Risk formatında)

### Neden?
Çünkü LLM'ler "hemen kod yaz" refleksiyle çalışır ve boş durum, çift
submit, telefon doğrulama, mobil, a11y, zaman dilimi, çakışma gibi
detayları atlar. Prompt-Guard bunları **ya sorar ya da düşünür**.
