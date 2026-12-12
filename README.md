# Policy claim checker

A small, dependency-free Python prototype that compares each answer sentence with the closest sentence in a reference policy. It labels claims `supported`, `partial`, `unsupported`, or `contradicts`, and includes the closest reference sentence as evidence.

## Run it

From this folder:

```sh
python -m unittest -v
python claimcheck.py policy.txt "Standard shipping takes 3 to 5 business days. Shipping is always free."
```

The CLI prints JSON with one result per answer sentence. The three assignment examples are in `examples.py`; tests exercise those examples and a contradiction case.

## How it works

The checker removes common function words, measures what fraction of each answer sentence's remaining words occur in the single best-matching policy sentence, and applies fixed thresholds: 0.80 for supported and 0.40 for partial. Low overlap is unsupported. If a high-overlap pair differs in whether it contains a negation word, it is flagged as contradicting. The returned evidence and score make the rule visible.

## Known limitation / what I would change

Word overlap is not entailment: it can miss paraphrases and mishandle numbers, exceptions, and negation scope. It may also call a claim partial simply because some vocabulary overlaps. I would next add explicit extraction and comparison for dates, quantities, and policy conditions, then evaluate the thresholds on a labeled set of real support answers. This prototype does not establish that a claim is true; it only reports lexical evidence in this document.
