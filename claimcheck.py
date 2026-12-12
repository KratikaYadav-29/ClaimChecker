"""A tiny, dependency-free reference checker for customer support answers.

This is a lexical baseline, not a natural-language inference model. It deliberately
returns the evidence and overlap score so a reviewer can inspect its reasoning.
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "been", "being", "by",
    "can", "could", "did", "do", "does", "for", "from", "had", "has",
    "have", "if", "in", "into", "is", "it", "may", "might", "must",
    "of", "on", "or", "our", "shall", "should", "the", "their", "this",
    "to", "under", "until", "was", "were", "will", "with", "would", "you",
}
NEGATIONS = {"no", "not", "never", "cannot", "can't", "won't", "isn't", "aren't"}


@dataclass
class Verdict:
    claim: str
    verdict: str
    score: float
    evidence: str | None


def sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text.strip()) if s.strip()]


def tokens(text: str) -> set[str]:
    words = set(re.findall(r"[a-z0-9]+(?:'[a-z]+)?", text.lower()))
    return {w for w in words if w not in STOPWORDS}


def check(reference: str, answer: str) -> list[Verdict]:
    """Classify each answer sentence using best-sentence token coverage.

    >= 0.8 is supported; >= 0.4 is partial; lower overlap is unsupported.
    A high-overlap sentence with opposite negation polarity is marked contradicts.
    """
    ref_sentences = sentences(reference)
    ref_tokens = [tokens(s) for s in ref_sentences]
    verdicts: list[Verdict] = []
    for claim in sentences(answer):
        claim_tokens = tokens(claim)
        if not claim_tokens or not ref_sentences:
            verdicts.append(Verdict(claim, "unsupported", 0.0, None))
            continue
        scores = [len(claim_tokens & words) / len(claim_tokens) for words in ref_tokens]
        best_index = max(range(len(scores)), key=scores.__getitem__)
        score = scores[best_index]
        evidence = ref_sentences[best_index]
        answer_neg = bool(tokens(claim) & NEGATIONS)
        evidence_neg = bool(tokens(evidence) & NEGATIONS)
        if score >= 0.6 and answer_neg != evidence_neg:
            label = "contradicts"
        elif score >= 0.8:
            label = "supported"
        elif score >= 0.4:
            label = "partial"
        else:
            label = "unsupported"
        verdicts.append(Verdict(claim, label, round(score, 2), evidence if score else None))
    return verdicts


def main() -> None:
    parser = argparse.ArgumentParser(description="Check answer claims against a policy text.")
    parser.add_argument("reference", type=Path, help="Path to the reference policy text")
    parser.add_argument("answer", help="AI answer to check")
    args = parser.parse_args()
    result = [asdict(v) for v in check(args.reference.read_text(encoding="utf-8"), args.answer)]
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
