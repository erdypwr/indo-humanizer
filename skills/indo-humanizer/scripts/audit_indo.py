#!/usr/bin/env python3
"""
audit_indo.py - Zero-dependency Indonesian AI-Slop & Naturalness Checker
Part of the Indo Humanizer skill package.

Usage:
    python3 scripts/audit_indo.py path/to/file.txt
    echo "Teks kamu di sini" | python3 scripts/audit_indo.py
"""

import argparse
import json
import math
import re
import sys
from pathlib import Path

AI_CLICHES = [
    r"\bdi era digital yang serba cepat\b",
    r"\bdalam lanskap modern\b",
    r"\bpenting untuk dicatat bahwa\b",
    r"\bperlu digarisbawahi bahwa\b",
    r"\btidak dapat dipungkiri\b",
    r"\bsebagai kesimpulan\b",
    r"\bsemoga membantu\b",
    r"\bjangan ragu untuk\b",
    r"\bada lagi yang bisa saya bantu\b",
    r"\btentu saja!\s*",
    r"\bsemoga email ini menemukan anda\b",
]

ENGLISH_CALQUES = [
    r"\bbermain peran krusial\b",
    r"\bmemainkan peran krusial\b",
    r"\bmembuka potensi penuh\b",
    r"\bmemanfaatkan kekuatan\b",
    r"\bmenavigasi tantangan\b",
    r"\bdi penghujung hari\b",
    r"\bmengubah permainan\b",
    r"\bmembawa .{0,25} ke level berikutnya\b",
    r"\bmenyelami lebih dalam\b",
    r"\bselami lebih dalam\b",
]

REDUNDANT_PHRASES = [
    r"\badalah merupakan\b",
    r"\bmerupakan adalah\b",
    r"\bagar supaya\b",
    r"\bsangat\s+\w+\s+sekali\b",
    r"\bdemi untuk\b",
    r"\bpara\s+\w+-\w+\b",
]

STIFF_OPENERS = [
    "selain itu,",
    "lebih lanjut,",
    "di samping itu,",
    "oleh karena itu,",
    "dengan demikian,",
]


def split_sentences(text: str) -> list[str]:
    cleaned = re.sub(r"```[\s\S]*?```", " ", text)
    parts = re.split(r"(?<=[.!?])\s+|\n+", cleaned.strip())
    return [p.strip() for p in parts if len(p.strip().split()) >= 3]


def audit_text(text: str) -> dict:
    findings = []
    penalty = 0

    # 1. Em-dash & En-dash check (strict rule)
    em_count = text.count("\u2014")
    en_count = text.count("\u2013")
    if em_count or en_count:
        total_dash = em_count + en_count
        penalty += min(30, total_dash * 12)
        findings.append({
            "category": "forbidden_dash",
            "severity": "high",
            "count": total_dash,
            "detail": f"Ditemukan {em_count} em-dash dan {en_count} en-dash. Ganti dengan koma, titik, titik dua, atau tanda kurung."
        })

    # 2. AI cliches
    for pat in AI_CLICHES:
        matches = re.findall(pat, text, flags=re.IGNORECASE)
        if matches:
            penalty += len(matches) * 10
            findings.append({
                "category": "ai_cliche",
                "severity": "high",
                "count": len(matches),
                "detail": f"Frasa klise AI terdeteksi: '{matches[0]}'"
            })

    # 3. English calques
    for pat in ENGLISH_CALQUES:
        matches = re.findall(pat, text, flags=re.IGNORECASE)
        if matches:
            penalty += len(matches) * 8
            findings.append({
                "category": "english_calque",
                "severity": "medium",
                "count": len(matches),
                "detail": f"Terjemahan kaku dari bahasa Inggris: '{matches[0]}'"
            })

    # 4. Redundant Indonesian phrases
    for pat in REDUNDANT_PHRASES:
        matches = re.findall(pat, text, flags=re.IGNORECASE)
        if matches:
            penalty += len(matches) * 5
            findings.append({
                "category": "redundant_phrase",
                "severity": "low",
                "count": len(matches),
                "detail": f"Frasa mubazir: '{matches[0]}'"
            })

    # 5. Repetitive stiff paragraph openers
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
    opener_hits = 0
    for p in paragraphs:
        low = p.lower()
        if any(low.startswith(op) for op in STIFF_OPENERS):
            opener_hits += 1
    if opener_hits >= 2:
        penalty += opener_hits * 6
        findings.append({
            "category": "stiff_paragraph_openers",
            "severity": "medium",
            "count": opener_hits,
            "detail": f"{opener_hits} paragraf dibuka dengan konjungsi kaku berturut-turut (Selain itu/Lebih lanjut/Oleh karena itu)."
        })

    # 6. Contrast cliche "tidak hanya ... tetapi juga ..."
    contrast_hits = re.findall(r"\btidak hanya\b.{1,80}\btetapi juga\b", text, flags=re.IGNORECASE)
    if contrast_hits:
        penalty += len(contrast_hits) * 6
        findings.append({
            "category": "contrast_cliche",
            "severity": "low",
            "count": len(contrast_hits),
            "detail": "Pola 'tidak hanya ... tetapi juga ...' terdeteksi. Pertimbangkan kalimat yang lebih langsung."
        })

    # 7. Sentence length burstiness (only for texts with >= 4 sentences)
    sentences = split_sentences(text)
    burstiness = None
    if len(sentences) >= 4:
        lengths = [len(s.split()) for s in sentences]
        mean = sum(lengths) / len(lengths)
        variance = sum((x - mean) ** 2 for x in lengths) / len(lengths)
        std_dev = math.sqrt(variance)
        cv = std_dev / mean if mean > 0 else 0.0
        burstiness = round(cv, 2)
        if cv < 0.22:
            penalty += 8
            findings.append({
                "category": "monotone_rhythm",
                "severity": "low",
                "count": len(sentences),
                "detail": f"Panjang kalimat terlalu seragam (CV={burstiness}). Variasikan kalimat pendek dan panjang."
            })

    score = max(0, min(100, 100 - penalty))
    if score >= 85:
        verdict = "Natural"
    elif score >= 65:
        verdict = "Cukup Natural (perlu poles ringan)"
    else:
        verdict = "Terasa Khas AI (perlu sunting ulang)"

    return {
        "score": score,
        "verdict": verdict,
        "word_count": len(text.split()),
        "sentence_count": len(sentences),
        "rhythm_cv": burstiness,
        "issue_count": len(findings),
        "findings": findings,
    }


def main():
    parser = argparse.ArgumentParser(description="Audit teks bahasa Indonesia dari pola AI slop.")
    parser.add_argument("file", nargs="?", help="Path file teks/markdown. Kosongkan untuk membaca dari stdin.")
    parser.add_argument("--json", action="store_true", help="Tampilkan output dalam format JSON.")
    args = parser.parse_args()

    if args.file:
        text = Path(args.file).read_text(encoding="utf-8")
    else:
        text = sys.stdin.read()

    if not text.strip():
        print("Error: teks kosong.", file=sys.stderr)
        sys.exit(1)

    result = audit_text(text)

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    print(f"Skor Naturalness : {result['score']}/100 ({result['verdict']})")
    print(f"Jumlah Kata      : {result['word_count']} | Kalimat: {result['sentence_count']} | Variasi Ritme (CV): {result['rhythm_cv']}")
    if not result["findings"]:
        print("Status           : Bersih, tidak ditemukan pola AI slop utama.")
    else:
        print(f"Temuan ({result['issue_count']}):")
        for idx, item in enumerate(result["findings"], 1):
            print(f"  {idx}. [{item['severity'].upper()}] {item['detail']}")


if __name__ == "__main__":
    main()
