from utils import check_password_strength


def display_result(password, label, score, feedback):
    """Display the password strength result in a clean format."""
    print("\n" + "=" * 40)
    print(f"  Password Strength: {label}  ({score}/6)")
    print("=" * 40)

    if feedback:
        print("\nSuggestions to improve:")
        for tip in feedback:
            print(f"  - {tip}")
    else:
        print("\n  Your password is excellent!")

    print()


def main():
    print("=" * 40)
    print("       Password Strength Checker")
    print("=" * 40)

    while True:
        password = input("\nEnter a password to check (or 'q' to quit): ")

        if password.lower() == "q":
            print("Goodbye!")
            break

        if not password:
            print("Please enter a password.")
            continue

        label, score, feedback = check_password_strength(password)
        display_result(password, label, score, feedback)


if __name__ == "__main__":
    main()
