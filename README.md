# Setup

1) Install Python 3.13

- Recommended: Download and run the official installer from Python.org: https://www.python.org/downloads/windows/
- Alternatively on Windows 10/11 you can use `winget` (if available) to install Python.

2) Create the virtual environment and install dependencies

Open PowerShell in the repository root and run:

```powershell
.\setup_venv.ps1
```

The script will attempt to use `py -3.13` when available, otherwise it will fall back to `python`.

3) Activate and run

```powershell
.\.venv\Scripts\Activate.ps1
python main.py
```
