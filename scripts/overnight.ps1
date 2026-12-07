# Overnight self-finalizing training: train (resume from checkpoint) -> write
# RESULTS.md + save trained model -> commit & push to GitHub. Runs detached so it
# survives Claude Code session restarts; checkpoints every 5s so a machine sleep
# only pauses progress (resume by re-running this).
param([double]$Hours = 10.3)

Set-Location "C:\Users\kenne\Documents\Blue and Red Team Models"
$log = "runs\train-5h\overnight.log"
# Use the explicit interpreter that has numpy/torch (a scheduled task's PATH may
# resolve a different, bare `python`).
$PY = "C:\Python314\python.exe"
if (-not (Test-Path $PY)) { $PY = (Get-Command python).Source }
"=== overnight wrapper start $(Get-Date -Format 'u') (hours=$Hours, py=$PY) ===" | Out-File -Append -Encoding utf8 $log

# record progress before, so we never push a junk commit if training didn't run
$before = 0
try { $before = [int](Get-Content runs\train-5h\status.json -Raw | ConvertFrom-Json).steps } catch {}

# 1. train (resume from the existing checkpoint)
& $PY -m trojan_forge --rtl-only --load runs/train-5h --run-dir runs/train-5h --hours $Hours --quiet *>> $log
"=== training exited $(Get-Date -Format 'u') ===" | Out-File -Append -Encoding utf8 $log

$after = 0
try { $after = [int](Get-Content runs\train-5h\status.json -Raw | ConvertFrom-Json).steps } catch {}
if ($after -le $before) {
    "no training progress ($before -> $after); skipping finalize/commit/push" | Out-File -Append -Encoding utf8 $log
    exit 1
}

# 2. finalize: RESULTS.md + trained_model/
& $PY scripts\finalize_training.py runs\train-5h *>> $log

# 3. commit & push (credential manager supplies auth non-interactively)
if (Test-Path RESULTS.md) {
    git add trained_model RESULTS.md scripts\finalize_training.py scripts\overnight.ps1 2>> $log
    git commit -m @'
Overnight training results: push trained model + RESULTS.md

Resumed rtl-only Hide/Hunt/Fix co-training to the scheduled stop; finalize_training
summarised the learning curves and final metrics into RESULTS.md and saved the
trained weights to trained_model/checkpoint.pkl.

Co-Authored-By: Claude Opus 4.8 <noreply@anthropic.com>
'@ *>> $log
    git push origin main *>> $log
    "=== pushed $(Get-Date -Format 'u') ===" | Out-File -Append -Encoding utf8 $log
} else {
    "finalize produced no RESULTS.md; skipped commit" | Out-File -Append -Encoding utf8 $log
}
