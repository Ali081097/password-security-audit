from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"

def load_lines(file_path: Path) -> list[str]:
    if not file_path.exists():
        return []
    return [line.strip() for line in file_path.read_text(encoding="utf-8").splitlines() if line.strip()]

def analyze_password(pw: str, common_words: set[str]) -> dict:
    reasons = []
    score = 0

    if len(pw) < 8:
        reasons.append("Too short (<8)")
    else:
        score += 1

    has_lower = any(c.islower() for c in pw)
    has_upper = any(c.isupper() for c in pw)
    has_digit = any(c.isdigit() for c in pw)
    has_symbol = any(not c.isalnum() for c in pw)

    if has_lower and has_upper:
        score += 1
    else:
        reasons.append("Missing upper/lower mix")

    if has_digit:
        score += 1
    else:
        reasons.append("No digits")

    if has_symbol:
        score += 1
    else:
        reasons.append("No symbols")

    if pw.lower() in common_words:
        reasons.append("Common password/word")
        score = max(0, score - 2)

    if score <= 1:
        strength = "WEAK"
    elif score == 2:
        strength = "MEDIUM"
    else:
        strength = "STRONG"

    return {"password": pw, "strength": strength, "reasons": reasons}

def analyze_sample_passwords():
    sample_file = DATA_DIR / "sample_passwords.txt"
    common_file = DATA_DIR / "common_words.txt"

    passwords = load_lines(sample_file)
    common_words = set(load_lines(common_file))

    if not passwords:
        print(f"[!] No passwords found in: {sample_file}")
        return

    print(f"Loaded {len(passwords)} passwords.")
    print("-" * 40)

    for pw in passwords:
        res = analyze_password(pw, common_words)
        reasons_text = ", ".join(res["reasons"]) if res["reasons"] else "OK"
        print(f"{res['strength']:7} | {pw:20} | {reasons_text}")