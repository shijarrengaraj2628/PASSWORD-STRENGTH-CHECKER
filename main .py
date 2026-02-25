import re
import time

def has_min_length(password):
    return len(password) >= 8

def has_uppercase(password):
    return bool(re.search(r"[A-Z]", password))

def has_lowercase(password):
    return bool(re.search(r"[a-z]", password))

def has_digit(password):
    return bool(re.search(r"[0-9]", password))

def has_special_char(password):
    return bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", password))

def calculate_strength(password):
    score = 0
    
    if has_min_length(password):
        score += 1
    if has_uppercase(password):
        score += 1
    if has_lowercase(password):
        score += 1
    if has_digit(password):
        score += 1
    if has_special_char(password):
        score += 1
        
    return score

def strength_message(score):
    if score == 5:
        return "Very Strong Password 💪"
    elif score == 4:
        return "Strong Password 🔥"
    elif score == 3:
        return "Medium Password 🙂"
    else:
        return "Weak Password ❌"

def progress_bar(score):
    bar = "█" * score + "-" * (5 - score)
    return f"[{bar}] {score}/5"

def detailed_report(password):
    print("\nDetailed Report:")
    print("Length Check:", "Pass" if has_min_length(password) else "Fail")
    print("Uppercase Check:", "Pass" if has_uppercase(password) else "Fail")
    print("Lowercase Check:", "Pass" if has_lowercase(password) else "Fail")
    print("Digit Check:", "Pass" if has_digit(password) else "Fail")
    print("Special Character Check:", "Pass" if has_special_char(password) else "Fail")


password = input("Enter your password: ")

print("\nAnalyzing password...")
time.sleep(1)

score = calculate_strength(password)
message = strength_message(score)

print("\nPassword Strength:", message)
print("Strength Meter:", progress_bar(score))
print("Score:", score, "/ 5")

detailed_report(password)
