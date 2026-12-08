"""Analyze a small text collection and probe a rule-based sentiment scorer."""

import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TOKEN = re.compile(r"[^\W_]+(?:['’][^\W_]+)*", flags=re.UNICODE)
CLAUSE = re.compile(r"[.!?,;:]+")
STOP_WORDS = set("the a an and but with to from for of in their can may".split())
NEGATORS = {"not", "never", "no"}
LEXICON = {"clear": 1, "enjoyed": 1, "useful": 1, "great": 1,
           "incorrect": -1, "errors": -1, "broken": -1}


def tokenize(text):
    return TOKEN.findall(text.casefold())


def sentiment(text):
    score = 0
    for clause in CLAUSE.split(text):
        words = tokenize(clause)
        for index, word in enumerate(words):
            value = LEXICON.get(word, 0)
            negated = bool(NEGATORS.intersection(words[max(0, index - 2):index]))
            score += -value if negated else value
    return "positive" if score > 0 else "negative" if score < 0 else "neutral"


def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def frequencies(words):
    return dict(sorted(Counter(words).items(), key=lambda item: (-item[1], item[0]))[:5])


def analyze(documents, probes):
    tokens = [word for row in documents for word in tokenize(row["text"])]
    examples = [
        {**row, "predicted": sentiment(row["text"])}
        for row in probes
    ]
    return {
        "documents": [
            {"id": row["id"], "characters": len(row["text"]),
             "tokens": len(tokenize(row["text"])), "sentiment": sentiment(row["text"])}
            for row in documents
        ],
        "total_tokens": len(tokens),
        "top_terms": frequencies(tokens),
        "top_terms_without_stop_words": frequencies(w for w in tokens if w not in STOP_WORDS),
        "sentiment_probes": examples,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--documents", type=Path, default=ROOT / "data/documents.csv")
    parser.add_argument("--examples", type=Path, default=ROOT / "data/sentiment_examples.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "results/analysis.json")
    args = parser.parse_args()
    result = analyze(read_rows(args.documents), read_rows(args.examples))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8")
