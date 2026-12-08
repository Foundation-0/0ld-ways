# Hypotheses

One JSON file per hypothesis, named `<id>.json`, following
[`schemas/hypothesis.v1.schema.json`](../schemas/hypothesis.v1.schema.json).

Each record states a claim, what should be observed if it holds, the result
that would count against it, and the control that keeps the test honest. Read
them rendered in [HYPOTHESES.md](../HYPOTHESES.md). See
[METHOD.md](../METHOD.md) section 3 for how status and novelty move.

After editing, run `python3 -I -B tools/oldways.py fmt` and then `build`.
