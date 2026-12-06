# Password Strength Analyzer

## Project objective

This is a beginner-friendly Python security automation project. It evaluates **fictional test passwords** for common weaknesses and provides a **Weak**, **Moderate**, or **Strong** educational rating with suggestions.

## Features

- Reviews password length and recommends longer passwords/passphrases.
- Checks against a small built-in list of common passwords.
- Detects repeated characters (for example, `aaaa`) and predictable four-character ascending or descending sequences (such as `1234` or `abcd`).
- Provides clear feedback without printing the password back to the screen.
- Includes automated tests for example passwords and error handling.

## Requirements

- Python 3.10 or newer (no additional packages required)
- VS Code or a regular terminal (Mac, Windows, or Linux)

## Run the project

Open a terminal in this folder and enter:

```bash
python3 password_analyzer.py
```

On Windows, `python password_analyzer.py` may be needed. The program hides your entry. **Use made-up passwords only** for classroom tests.

## Run the tests

```bash
python3 -m unittest -v test_passwords.py
```

The tests use fictional passwords and should show `Ran 10 tests` and `OK`.

## Testing and evidence

Capture your own screenshots of (1) the program rating a short fictional password, (2) a common password, (3) a longer fictional passphrase, and (4) the test suite with its final `OK` output. To show the date and time, run `date` in your terminal just before or after testing.

## Limitations and privacy

- Ratings are simplified estimates, **not proof** that a password cannot be guessed or breached.
- The included common-password list is intentionally small and **not a comprehensive breached-password database**.
- The project does not authenticate users, store passwords, check remote breach data, or use API keys.
- The Python script uses `getpass` so passwords are not echoed while entered, but local process safety depends on the environment. Do not test actual personal passwords.
- For production account systems, consult modern NIST guidance; this classroom demonstration is not a complete password policy or security verifier.

## Development assistance

This example implementation was created with ChatGPT assistance. Review, test, and describe any changes you make before submitting. Report AI assistance accurately in the final project report.

## References

National Institute of Standards and Technology. (2025). *Digital identity guidelines: Authentication and authenticator management (SP 800-63B-4)*. https://pages.nist.gov/800-63-4/sp800-63b.html
