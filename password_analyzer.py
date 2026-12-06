"""Educational password-strength analyzer. Uses no external packages.

Only evaluate fictional/test passwords. Input is never written to a file or logged.
Ratings are heuristic indicators, not guarantees of account security.
"""
import getpass
import re

COMMON_PASSWORDS = {
    "password", "password123", "123456", "12345678", "123456789",
    "qwerty", "qwerty123", "admin", "letmein", "welcome", "iloveyou",
    "abc123", "111111", "passw0rd", "monkey",
}


def has_sequence(value: str) -> bool:
    """Detect predictable 4-character ascending/descending letter or digit runs."""
    text = value.lower()
    for index in range(len(text) - 3):
        group = text[index:index + 4]
        if group.isdigit() or group.isalpha():
            codes = [ord(c) for c in group]
            if all(codes[j + 1] - codes[j] == 1 for j in range(3)):
                return True
            if all(codes[j + 1] - codes[j] == -1 for j in range(3)):
                return True
    return False


def analyze_password(password: str) -> tuple[str, list[str]]:
    """Return a heuristic rating and useful explanations without echoing the password."""
    if not isinstance(password, str):
        raise TypeError("Password must be text")
    feedback = []
    score = 0
    if not password:
        return "Weak", ["Enter a fictional test password to analyze."]
    if len(password) < 8:
        feedback.append("Very short: consider a much longer password or passphrase.")
    elif len(password) < 15:
        score += 1
        feedback.append("Consider at least 15 characters for a single-factor password.")
    else:
        score += 3
    if password.lower() in COMMON_PASSWORDS:
        feedback.append("This matches a password in the small built-in common-password list.")
        return "Weak", feedback + ["Choose a unique password or a generated passphrase."]
    if re.search(r"(.)\1{2,}", password, flags=re.IGNORECASE):
        feedback.append("Repeated characters were found; avoid predictable patterns.")
    else:
        score += 1
    if has_sequence(password):
        feedback.append("A predictable sequence was found (such as 1234 or abcd).")
    else:
        score += 1
    if password.isalpha() or password.isdigit():
        feedback.append("This password relies on only one character type; consider a less predictable phrase.")
    else:
        score += 1
    if len(set(password.lower())) < max(4, len(password) // 3):
        feedback.append("Many characters repeat; a less predictable choice may help.")
    else:
        score += 1
    if len(password) < 8 or score <= 2:
        rating = "Weak"
    elif score <= 5:
        rating = "Moderate"
    else:
        rating = "Strong"
    if not feedback:
        feedback.append("No patterns from this tool's limited checks were detected.")
    feedback.append("This rating is only an estimate, not a breach or compromise check.")
    return rating, feedback


def main() -> None:
    print("Password Strength Analyzer - educational demo")
    print("Use fictional test passwords only; input is not saved or displayed.")
    try:
        password = getpass.getpass("Enter a TEST password (input hidden): ")
        rating, feedback = analyze_password(password)
        print(f"Rating: {rating}")
        for item in feedback:
            print(f"- {item}")
    except (EOFError, KeyboardInterrupt):
        print("\nCancelled.")


if __name__ == "__main__":
    main()
