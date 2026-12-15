@echo off
rem Runs the three models one at a time (never together), on the dev and validation splits.
cd /d "%~dp0"
python -m unittest -q || goto :failed
python check_dataset.py || goto :failed
for %%M in (qwen3:0.6b qwen3.5:0.8b qwen3.5:2b) do (
  echo ==== %%M ====
  ollama pull %%M || goto :failed
  python run_eval.py --models %%M || goto :failed
  ollama stop %%M
)
echo.
echo Done. Send the folders inside "results" (each has report.md, results.json, safety_review.csv).
pause
exit /b 0
:failed
echo.
echo Something failed. Copy the messages above and send them. See WINDOWS_INSTRUCTIONS.md, section 6.
pause
exit /b 1
