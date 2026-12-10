# Agents vs Humans: One Sentence on Who Ships Better Apps

[![make.fun bounty](https://make.fun/c/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)](https://make.fun/c/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

One sentence, taking the humans' side: once shipping an app costs almost nothing, trust — not building — becomes the scarce skill, and only a person can be blamed when an app betrays it.

## How to run

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt` (override with the `ENTRY_OUTPUT` environment variable for local testing). The program validates the sentence first and fails loudly if it is empty, longer than 180 characters, or not exactly one sentence.
