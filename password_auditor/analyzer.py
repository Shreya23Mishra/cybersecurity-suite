import re
import string

COMMON_WORDS = [
  
"password", "admin", "welcome", "login", "letmein",
    "monkey", "dragon", "master", "sunshine", "princess",
    "football", "shadow", "superman", "batman", "iloveyou",
    "trustno", "hello", "charlie", "donald", "michael",
    "jessica", "thomas", "jordan", "harley", "ranger"

]

KEYBOARD_WALKS = [
    
    "qwerty", "qwertyuiop", "asdfgh", "asdfghjkl",
    "zxcvbn", "zxcvbnm", "123456", "1234567890",
    "abcdef", "abcdefgh", "654321", "0987654321"
    
]

LEET_MAP = {
    
    "@": "a", "4": "a", "3": "e", "1": "i", "!": "i",
    "0": "o", "$": "s", "5": "s", "7": "t", "+": "t",
    "8": "b", "6": "g", "9": "g", "1": "l"

}

def decode_leet(password):
    decoded = " "
    for char in password.lower():
        if char in LEET_MAP:
            decoded += LEET_MAP[char]
        else:
            decoded += char
    return decoded


def detect_patterns(password):
    patterns_found = []
    lower = password.lower()
    decoded = decode_leet(password)
    
    for word in COMMON_WORDS:
        if word in lower :
            patterns_found.append(f"Common word detected: '{word}'")
            break
        
    for word in COMMON_WORDS:
        if word in decoded and word not in lower:
            patterns_found.append(f"Leet speak detected: '{word}' disguised with symbols")
            break
        
    for walk in KEYBOARD_WALKS:
        if walk in lower:
            patterns_found.append(f"Keyboard walk detected: '{walk}'")
            break
        
    if re.search(r'(19|20)\d{2}', password):
        patterns_found.append("Year pattern detected: e.g. 1998, 2024")

    if re.search(r'\b(0[1-9]|[12]\d|3[01])(0[1-9]|1[0-2])\d{2,4}\b', password):
        patterns_found.append("Date pattern detected: e.g. 15061998")

    if re.search(r'(.)\1{2,}', password):
        patterns_found.append("Repeated characters detected: e.g. aaa, 111")

    if re.search(r'[A-Z][a-z]+\d{2,4}[^a-zA-Z0-9]?$', password):
        patterns_found.append("Name + Year pattern detected: e.g. John2024!")
        
    if re.search(r'^[A-Z][a-z]+[^a-zA-Z0-9][A-Z][a-z]+$', password):
        patterns_found.append("Two word pattern detected: e.g. BlueSky, Red$Fox")

    if re.search(r'(\w)\1+', password.lower()) and len(set(password.lower())) < 5:
        patterns_found.append("Low character variety detected")

    if not patterns_found:
        patterns_found.append("No common patterns detected")

    return patterns_found

def estimate_brute_force_time(entropy):
    BASIC_SPEED = 1_000_000_000
    MODERN_SPEED = 100_000_000_000_000

    total_combinations = 2 ** entropy

    basic_seconds = total_combinations / BASIC_SPEED
    modern_seconds = total_combinations / MODERN_SPEED
    
    def format_time(seconds):
        if seconds < 1:
            return "less than 1 second"
        elif seconds < 60:
            return f"{int(seconds)} seconds"
        elif seconds < 3600:
            return f"{int(seconds / 60)} minutes"
        elif seconds < 86400:
            return f"{int(seconds / 3600)} hours"
        elif seconds < 31536000:
            return f"{int(seconds / 86400)} days"
        elif seconds < 3153600000:
            return f"{int(seconds / 31536000)} years"
        elif seconds < 3153600000000:
            return f"{int(seconds / 3153600000)} thousand years"
        elif seconds < 3153600000000000:
            return f"{int(seconds / 3153600000000)} million years"
        else:
            return "longer than the age of the universe"
        
    return {
        "basic_computer": format_time(basic_seconds),
        "modern_computer": format_time(modern_seconds)
    }
    
def assess_dictionary_attack(password):
    lower = password.lower()
    decoded = decode_leet(password)

    for word in COMMON_WORDS:
        if word in lower or word in decoded:
            return "Very Likely"

    for walk in KEYBOARD_WALKS:
        if walk in lower:
            return "Very Likely"

    if re.search(r'(19|20)\d{2}', password):
        return "Likely"
    
    if len(password) < 8:
        return "Likely"

    return "Unlikely"

def assess_credential_stuffing(breach_count):
    if breach_count is None:
        return "Unknown"
    elif breach_count == 0:
        return "Low"
    elif breach_count < 1000:
        return "Medium"
    elif breach_count < 1000000:
        return "High"
    else:
        return "Critical"

def analyze(password, entropy, breach_count):
    return {
        "patterns": detect_patterns(password),
        "brute_force": estimate_brute_force_time(entropy),
        "dictionary_attack": assess_dictionary_attack(password),
        "credential_stuffing": assess_credential_stuffing(breach_count)
    }