import re

def check_password_strength(password):
    length_error = len(password) < 8
    digit_error = re.search(r"\d", password) is None
    uppercase_error = re.search(r"[A-Z]", password) is None
    lowercase_error = re.search(r"[a-z]", password) is None
    symbol_error = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None

    errors = sum([length_error, digit_error, uppercase_error, lowercase_error, symbol_error])

    if errors == 0:
        return "Strong"
    elif errors <= 2:
        return "Moderate"
    else:
        return "Weak"

if __name__ == "__main__":
    print("=== Password Complexity Checker ===")
    user_password = input("Enter a password to check: ").strip()
    strength = check_password_strength(user_password)
    print(f"Password Strength: {strength}")
