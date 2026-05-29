# Usage: Run this in PowerShell from the repository root.
# If Python 3.13 is installed as `py -3.13` or `python` pointing to 3.13.

Write-Host "Creating virtual environment in .venv..."

# Prefer the py launcher for explicit version targeting, fallback to python
$pythonExe = $null
try {
    $pyTest = & py -3.13 -c "import sys;print(sys.executable)" 2>$null
    if ($LASTEXITCODE -eq 0) { $pythonExe = "py -3.13" }
} catch {}
if (-not $pythonExe) {
    try {
        $pyTest = & python -c "import sys;print(sys.version)" 2>$null
        if ($LASTEXITCODE -eq 0) { $pythonExe = "python" }
    } catch {}
}

if (-not $pythonExe) {
    Write-Error "Python 3.13 not found. Install Python 3.13 first (see README.md)."
    exit 1
}

& $pythonExe -m venv .venv
if ($LASTEXITCODE -ne 0) { Write-Error "Failed to create venv."; exit 1 }

Write-Host "Installing/Upgrading pip and required packages..."
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -r requirements.txt

Write-Host "Done. Activate the venv with: .\.venv\Scripts\Activate.ps1 and run your script: .venv\Scripts\python.exe main.py"
