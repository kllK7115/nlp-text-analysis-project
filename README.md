# NLP Text Analysis Project

**Project by Khalid**

An introductory NLP project that turns a six-document collection into a repeatable Python analysis. It covers tokenization, normalization, word frequency, and sentiment, with a small error analysis.

| Example | Expected | Rule-based output |
| --- | --- | --- |
| The instructions were clear. | Positive | Positive |
| The instructions were not clear. | Negative | Negative |
| Great, another broken translation. | Negative | Neutral |
| Great, another delay. | Negative | Positive |

The first pair shows how a local negation rule changes the result. The last two examples show how a positive word can cancel or outweigh the intended negative meaning. These hand-written probes illustrate behavior and do not estimate general performance.

## What the script does

- Extracts Unicode-aware tokens and normalizes case.
- Reports character and token counts by document.
- Compares the five most frequent tokens with and without a small stop-word list. Common function words such as **the** can otherwise dominate the list.
- Applies a small, inspectable sentiment lexicon with a clause-local negation rule and records predictions for six diagnostic cases.

The collection was reconstructed from the supplied project PDF. Several source lines were clipped, so their endings were completed for this runnable example. The original exercise reported TextBlob polarity of **0.20** for the student feedback example and **0.00** for the translation-error example. Those are reported values from the PDF. The runnable extension uses the included rules and does not require TextBlob.

## Run locally

Requires Python 3. No third-party packages are needed.

```bash
python analyze.py
```

The script writes [results/analysis.json](results/analysis.json). Pass `--documents` to analyze a UTF-8 CSV with `id,text` columns.

[TextBlob sentiment documentation](https://textblob.readthedocs.io/en/dev/quickstart.html#sentiment-analysis)
