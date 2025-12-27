# Password Security Audit Tool (Python)

A simple CLI tool that analyzes passwords and reports:
- Strength level (WEAK / STRONG)
- Reasons for weakness (length, missing character types, common words)

## Project structure
- `main.py` -> entry point
- `psaudit/` -> core modules
- `data/` -> sample passwords + common words list

## How to run
```bash
python main.py