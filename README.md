# Password Strength Checker

A command-line tool that evaluates the strength of a password based on multiple security criteria.

## Features

- Checks against 100,000+ most commonly used passwords
- Scores password based on length, character variety, and complexity
- Provides specific feedback and suggestions to improve weak passwords
- Supports repeated checks in a single session

## How It Works

Passwords are scored across 6 criteria:

| Criteria | Points |
|---|---|
| Length >= 8 characters | +1 |
| Length >= 12 characters | +1 (bonus) |
| Contains lowercase letters | +1 |
| Contains uppercase letters | +1 |
| Contains digits | +1 |
| Contains special characters | +1 |

| Score | Strength |
|---|---|
| 0 (common password) | Very Weak |
| 1–2 | Weak |
| 3–4 | Medium |
| 5 | Strong |
| 6 | Very Strong |

## Usage

```bash
# Clone the repo
git clone https://github.com/EXE901/password-checker.git
cd password-checker

# Run the checker
python main.py
```

No external dependencies — uses Python standard library only.

## Example Output

```
========================================
       Password Strength Checker
========================================

Enter a password to check (or 'q' to quit): hello123

========================================
  Password Strength: Weak  (2/6)
========================================

Suggestions to improve:
  - Use at least 8 characters.
  - Consider using 12+ characters for extra security.
  - Add uppercase letters.
  - Add special characters (e.g. !@#$%).
```

## Project Structure

```
password_checker/
│── main.py               # Entry point, handles user interaction
│── utils.py              # Core logic — scoring and evaluation
│── common_passwords.txt  # List of commonly used passwords
│── README.md
```

## Tech Stack

- Python 3.x
- Standard library only (`string` module)

## What I Learned

- Modular code structure (separating logic from interface)
- File I/O in Python
- Working with sets for efficient lookups
- Building CLI tools with user feedback loops
