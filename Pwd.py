import re

def password_strength(password):
    score = 0
    feedback = []

    # Length check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password is too short (minimum 8 characters).")

    # Uppercase check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    # Lowercase check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")    

    # Number check
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add numbers.")

    # Special character check
    if re.search(r"[!@#$%^&*(){}<>?|:,.]", password):
        score += 1
    else:
        feedback.append("Add special characters.")      

    # Common password check
    common = ["password", "p@ssword", "123456", "qwerty", "zxcvbnm", "admin"]
    if password.lower() in common:
        feedback.append("Password is too common.")

    # Final strength decision
    if score >= 6:
        strength = "Strong"
    elif score >= 4:
        strength = "Medium"
    else:
        strength = "Weak"

    return strength, feedback


# Running the code 
pwd = input("Enter a password: ")
strength, feedback = password_strength(pwd)
print(f"Password strength: {strength}")
for it in feedback:
    print(f"- {it}")

