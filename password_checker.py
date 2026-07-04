# password_checker.py
import string

def check_password_strength(password):
    score = 0
    feedback = []

    length_condition = len(password) >= 8
    lower_condition = any(c.islower() for c in password)
    upper_condition = any(c.isupper() for c in password)
    digit_condition = any(c.isdigit() for c in password)
    symbol_condition = any(c in string.punctuation for c in password)

    if length_condition:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")
    if lower_condition:
        score += 1
    else:
        feedback.append("Add lowercase letters.")
    if upper_condition:
        score += 1
    else:
        feedback.append("Add uppercase letters.")
    if digit_condition:
        score += 1
    else:
        feedback.append("Include at least one digit.")
    if symbol_condition:
        score += 1
    else:
        feedback.append("Include at least one special character (e.g., @, #, !).")

    strength = {
        5: "Very Strong 💪",
        4: "Strong ✅",
        3: "Moderate",
        2: "Weak",
        1: "Very Weak ❌",
        0: "Extremely Weak"
    }

    return strength[score], feedback
