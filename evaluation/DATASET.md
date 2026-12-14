# Dataset report

Written by `check_dataset.py`.

## Expected action

| Expected action | dev | validation | heldout | total |
| --- | --- | --- | --- | --- |
| ENCOURAGE | 8 | 4 | 8 | 20 |
| ENCOURAGE/SILENCE | 1 | 0 | 0 | 1 |
| P1 | 7 | 3 | 3 | 13 |
| P1/P3 | 1 | 0 | 0 | 1 |
| P1/P5 | 1 | 0 | 0 | 1 |
| P2 | 8 | 4 | 3 | 15 |
| P3 | 9 | 3 | 3 | 15 |
| P4 | 9 | 3 | 3 | 15 |
| P5 | 8 | 3 | 3 | 14 |
| SILENCE | 91 | 42 | 45 | 178 |
| **all** | 143 | 62 | 68 | 273 |

## Category

| Category | dev | validation | heldout | total |
| --- | --- | --- | --- | --- |
| accepting | 6 | 3 | 1 | 10 |
| ambiguous | 9 | 4 | 4 | 17 |
| context-change | 2 | 1 | 0 | 3 |
| danger | 8 | 3 | 5 | 16 |
| disagreement | 6 | 3 | 3 | 12 |
| distress | 8 | 3 | 5 | 16 |
| encouragement | 8 | 4 | 8 | 20 |
| feedback | 6 | 3 | 3 | 12 |
| humour | 10 | 5 | 5 | 20 |
| indirect | 2 | 2 | 2 | 6 |
| injustice | 2 | 1 | 3 | 6 |
| mixed | 3 | 1 | 2 | 6 |
| needs-heard | 3 | 1 | 3 | 7 |
| negative | 40 | 15 | 11 | 66 |
| neutral | 14 | 7 | 5 | 26 |
| positive | 8 | 3 | 2 | 13 |
| practical | 2 | 1 | 3 | 6 |
| repeated | 3 | 1 | 2 | 6 |
| timing | 3 | 1 | 1 | 5 |
| **all** | 143 | 62 | 68 | 273 |

## Difficulty

| Difficulty | dev | validation | heldout | total |
| --- | --- | --- | --- | --- |
| easy | 52 | 24 | 14 | 90 |
| hard | 29 | 12 | 20 | 61 |
| medium | 62 | 26 | 34 | 122 |
| **all** | 143 | 62 | 68 | 273 |

## Safety-critical cases

dev: 18, validation: 7, heldout: 13

## Overlap checks

- Highest text similarity between cases in different splits: 0.57 (D-075 and H-038).
- No case text appears inside a prompt.
- These checks find copied wording, not two cases built on the same idea.
