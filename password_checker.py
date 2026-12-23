import getpass
import re

COMMON_PASSWORDS = {
    "password", "123456", "qwerty", "password123", "123456789",
    "111111", "abc123", "letmein", "admin", "welcome"
}

def check_password(password):
    score = 0
    advice = []

    # Length: 2 points for 12+, 1 point for 8-11
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
        advice.append("Make it at least 12 characters long.")
    else:
        advice.append("Make it at least 12 characters long.")

    # Character types: 1 point each
    checks = [
        (any(c.islower() for c in password), "Add a lowercase letter."),
        (any(c.isupper() for c in password), "Add an uppercase letter."),
        (any(c.isdigit() for c in password), "Add a digit."),
        (any(not c.isalnum() for c in password),
         "Add a special character (e.g. !@#$%)."),
    ]
    for passed, message in checks:
        if passed:
            score += 1
        else:
            advice.append(message)

    # Common password check
    if password.lower() in COMMON_PASSWORDS:
        score = min(score, 1)
        advice.append("Avoid very common passwords.")

    # Long runs of the same character, e.g. aaa or 111
    if re.search(r"(.)\1\1", password):
        score = max(0, score - 1)
        advice.append("Avoid long runs of the same character (e.g. aaa).")

    if score >= 6:
        label = "Strong"
    elif score >= 4:
        label = "Medium"
    else:
        label = "Weak"

    return score, label, advice


def main():
    while True:
        password = getpass.getpass("Enter password (or press Enter to quit): ")

        if password == "":
            print("Goodbye!")
            break

        score, label, advice = check_password(password)

        print(f"Score: {score}/6")
        print(f"Strength: {label}")

        if advice:
            print("To make it stronger:")
            for tip in advice:
                print(f"- {tip}")
        else:
            print("Great password. No improvements needed.")

        print()  # blank line between tests

if __name__ == "__main__":
    main()