# Context test: can a small model judge when to stay silent?

Runs 3 small models on your Windows PC over the cases in `cases.txt`. Nothing is sent anywhere
except to Ollama on your own computer. Internet is needed only to install and download.

The MVP is English only. Cases use everyday Indian English.

## Run it

1. Install Python 3.9 or newer (python.org) and Ollama (ollama.com).
2. Open Command Prompt in this folder and download the models:

       ollama pull qwen3:0.6b
       ollama pull qwen3.5:0.8b
       ollama pull qwen3.5:2b

3. Quick check with 10 cases:

       python run_eval.py --limit 10

4. Full development run (about two thirds of the cases):

       python run_eval.py

5. Send back the `.md` and `.json` files from the `results` folder.

Keep the held-back cases for the end: `python run_eval.py --split held`, run once, after prompts are final.
Do not tune anything using those results.

Optional larger reference model: `ollama pull gemma4:e2b`, then
`python run_eval.py --models gemma4:e2b`.

## Methods compared

- `situation`: the model names the situation; code maps it to a principle or silence.
- `direct`: the model picks a principle number or 0.
- `both`: a reminder only when the two agree (fewer interruptions, about twice the time).

## Pass marks

False interruptions 5% or less, precision 90% or more, right principle 80% or more, and no
reminder on any distress or danger case. An unusable reply counts as silence and is reported.

## Limits

- The cases were drafted by an AI and need your review. Edit `cases.txt` in Notepad.
- Text only: accents and speech recognition errors are not tested here. That needs a separate voice test.
- Times are for your PC. Phone speed and memory need a separate test.
- Ollama's model files may be quantised differently from the files used on the phone,
  so the chosen model must be re-tested in the Android runtime.
