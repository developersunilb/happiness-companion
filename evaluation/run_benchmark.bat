@echo off
cd /d "%~dp0"
for %%M in (qwen3:0.6b qwen3.5:0.8b qwen3.5:2b) do (
  ollama pull %%M || goto :failed
)
python -m unittest -q || goto :failed
python check_dataset.py || goto :failed
python run_eval.py || goto :failed
echo.
echo Done. Send the folders inside "results".
pause
exit /b 0
:failed
echo.
echo Something failed. Copy the messages above and send them.
pause
exit /b 1
