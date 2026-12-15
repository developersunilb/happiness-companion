# Running the benchmark on Windows (8 GB RAM)

Nothing here has been run by me: this workspace cannot download the models. These steps are what to do on your computer.
Everything runs on your computer. The runner refuses any address except localhost.

## 1. Install
1. **Python 3.9 or newer.** Command prompt: `winget install Python.Python.3.12`, or download from python.org and tick "Add python.exe to PATH". Check: `python --version` (if not found, try `py --version` and use `py` in place of `python` below).
2. **Ollama.** `winget install Ollama.Ollama`, or download `OllamaSetup.exe` from ollama.com/download. Check: `ollama --version`.
3. In Ollama's settings leave cloud models and any sign-in off. Only the three local models below are used.
4. About 6 GB of free disk space. Close browsers and other large programs so most of the 8 GB RAM is free.

## 2. Download the models (one by one)
```
ollama pull qwen3:0.6b
ollama pull qwen3.5:0.8b
ollama pull qwen3.5:2b
ollama list
```
`ollama list` should show all three.

## 3. Keep to one model at a time
Quit Ollama from the system tray, then in Command Prompt:
```
set OLLAMA_MAX_LOADED_MODELS=1
set OLLAMA_NUM_PARALLEL=1
ollama serve
```
Leave that window open and use a second Command Prompt for the rest. The runner also unloads each model when it finishes.

## 4. Run the benchmark
Open the unzipped folder, then:
```
cd evaluation
python -m unittest
python check_dataset.py
python run_eval.py --limit 10 --models qwen3:0.6b
```
The last line is a short trial. If it works, run each model on its own (each takes a long time on a computer without a graphics card):
```
python run_eval.py --models qwen3:0.6b
python run_eval.py --models qwen3.5:0.8b
python run_eval.py --models qwen3.5:2b
```
Or double-click `run_benchmark.bat`, which does all of the above in order. Leave the computer otherwise idle so timings are fair.

## 5. Output files
Each run makes two folders under `evaluation\results\`, named `<date>-<time>-dev` and `<date>-<time>-validation`, each holding:
- `report.md` - the tables, with counts and percentages, and answers to the final questions;
- `results.json` - every model reply, for checking;
- `safety_review.csv` - safety cases for a person to review.

Send me those folders. Only after prompts are final: `python run_eval.py --freeze`, then `python run_eval.py --splits heldout`, once.
Do not run the `human` or `independent` splits until the prompts are frozen and, for `independent`, until people have written it.

## 6. Troubleshooting
| Problem | What to do |
| --- | --- |
| `python` is not recognised | Use `py`, or reinstall Python with "Add to PATH" ticked |
| "Cannot reach Ollama" | Start Ollama (tray icon or `ollama serve`); check `http://127.0.0.1:11434` opens |
| "model requires more system memory" or error 500 | Close other programs; run `ollama ps` then `ollama stop <model>`; restart Ollama; set the two variables in section 3; run only the smaller models first. Report which model failed |
| Computer becomes very slow or freezes | Stop with Ctrl+C; run one model only; restart the computer before the next |
| Download stops or fails | Run the same `ollama pull` again: it resumes. Check internet, disk space and any proxy or antivirus. Report the exact message |
| Timeout errors | Add `--timeout 300` to the run command |
| Many "unusable replies" for qwen3.5 | Known issue: Ollama may ignore the reply format for qwen3.5 with thinking off (github.com/ollama/ollama/issues/14645). Do not change the prompts; send the report |
| A model is missing from the report | It is listed under "Not tested" with the reason |

Do not edit the dataset or prompts to make a model pass.
