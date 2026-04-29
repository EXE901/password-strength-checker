import string


def load_common_passwords(filepath="common_passwords.txt"):
    """Load common passwords from a file into a set for O(1) lookup."""
    try:
        with open(filepath, "r") as f:
            return set(p.strip().lower() for p in f if p.strip())
    except FileNotFoundError:
        return set()


def check_password_strength(password):
    """
    Evaluate password strength based on multiple criteria.

    Scoring:
        - Not in common passwords list
        - Length >= 8 characters (+1), >= 12 characters (+1 bonus)
        - Contains lowercase letters
        - Contains uppercase letters
        - Contains digits
        - Contains special characters

    Returns:
        tuple: (strength_label, score, feedback)
    """
    score = 0
    feedback = []
    common_passwords = load_common_passwords()

    # Check against common passwords
    if password.lower() in common_passwords:
        return "Very Weak", 0, ["This password is extremely common and easily guessable."]

    # Length checks
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters.")

    if len(password) >= 12:
        score += 1  # bonus for longer passwords
    else:
        feedback.append("Consider using 12+ characters for extra security.")

    # Character variety checks
    if any(c.islower() for c in password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    if any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("Add numbers.")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        feedback.append("Add special characters (e.g. !@#$%).")

    # Determine strength label
    if score <= 2:
        label = "Weak"
    elif score <= 4:
        label = "Medium"
    elif score == 5:
        label = "Strong"
    else:
        label = "Very Strong"

    return label, score, feedback
