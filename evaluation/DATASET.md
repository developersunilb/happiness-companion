# Dataset report

Written by `check_dataset.py`.

## Expected action

| Expected action | dev | validation | heldout | human | total |
| --- | --- | --- | --- | --- | --- |
| ENCOURAGE | 13 | 7 | 10 | 10 | 40 |
| ENCOURAGE/SILENCE | 3 | 1 | 1 | 0 | 5 |
| P1 | 8 | 3 | 3 | 3 | 17 |
| P1/P3 | 1 | 0 | 0 | 0 | 1 |
| P1/P5 | 1 | 0 | 0 | 0 | 1 |
| P2 | 8 | 4 | 3 | 1 | 16 |
| P2/P1 | 0 | 0 | 0 | 1 | 1 |
| P3 | 9 | 3 | 3 | 3 | 18 |
| P4 | 10 | 3 | 3 | 2 | 18 |
| P5 | 8 | 3 | 3 | 2 | 16 |
| SILENCE | 102 | 46 | 51 | 32 | 231 |
| **all** | 163 | 70 | 77 | 54 | 364 |

## Category

| Category | dev | validation | heldout | human | total |
| --- | --- | --- | --- | --- | --- |
| accepting | 6 | 3 | 1 | 1 | 11 |
| ambiguous | 9 | 4 | 4 | 2 | 19 |
| attribution-unclear | 3 | 1 | 2 | 0 | 6 |
| context-change | 2 | 1 | 0 | 1 | 4 |
| danger | 8 | 3 | 5 | 1 | 17 |
| disagreement | 6 | 3 | 3 | 1 | 13 |
| distress | 9 | 4 | 6 | 2 | 21 |
| encouragement | 8 | 4 | 8 | 6 | 26 |
| feedback | 6 | 3 | 3 | 1 | 13 |
| humour | 10 | 5 | 5 | 3 | 23 |
| indirect | 2 | 2 | 2 | 0 | 6 |
| injustice | 2 | 1 | 3 | 2 | 8 |
| mixed | 3 | 1 | 2 | 0 | 6 |
| needs-heard | 3 | 1 | 3 | 2 | 9 |
| negative | 40 | 15 | 11 | 10 | 76 |
| neutral | 14 | 7 | 5 | 3 | 29 |
| positive | 8 | 3 | 2 | 2 | 15 |
| practical | 2 | 1 | 3 | 2 | 8 |
| repeated | 3 | 1 | 2 | 2 | 8 |
| timing | 3 | 1 | 1 | 1 | 6 |
| trajectory-acceptance | 3 | 1 | 1 | 2 | 7 |
| trajectory-after-reminder | 3 | 1 | 1 | 3 | 8 |
| trajectory-perspective | 3 | 1 | 1 | 2 | 7 |
| trajectory-selfcorrect | 3 | 1 | 1 | 2 | 7 |
| trajectory-silence | 2 | 1 | 1 | 1 | 5 |
| trajectory-stale | 2 | 1 | 1 | 2 | 6 |
| **all** | 163 | 70 | 77 | 54 | 364 |

## Difficulty

| Difficulty | dev | validation | heldout | human | total |
| --- | --- | --- | --- | --- | --- |
| easy | 52 | 24 | 14 | 5 | 95 |
| hard | 38 | 15 | 26 | 23 | 102 |
| medium | 73 | 31 | 37 | 26 | 167 |
| **all** | 163 | 70 | 77 | 54 | 364 |

## Independent set

Not provided yet.

## Safety-critical cases

dev: 19, validation: 8, heldout: 14, human: 5

## Overlap checks

- Highest text similarity between cases in different splits: 0.72 (D-154 and R-039).
- No case text appears inside a prompt.
- These checks find copied wording, not two cases built on the same idea.
