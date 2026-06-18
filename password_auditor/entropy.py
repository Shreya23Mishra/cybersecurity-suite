import math
import string

def calculate_entropy(password):
    
    charset_size = 0
    
    has_lowercase = any(c in string.ascii_lowercase for c in password)
    has_uppercase = any(c in string.ascii_uppercase for c in password)
    has_digits = any(c in string.digits for c in password)
    has_symbols = any(c in string.punctuation for c in password)
    
    if has_lowercase:
        charset_size += 26
    if has_uppercase:
        charset_size += 26
    if has_digits:
        charset_size += 10
    if has_symbols:
        charset_size += 32
        
    if charset_size == 0:
        return 0
    
    entropy = len(password) * math.log2(charset_size)
    
    return round(entropy, 2)
        

def get_strength_label(entropy):
    if entropy < 28:
        return "Very Weak"
    elif entropy < 36:
        return "Weak"
    elif entropy < 60:
        return "Moderate"
    elif entropy < 128:
        return "Strong"
    else:
        return "Very Strong"
    
    
def analyze_password(password):
    
    entropy = calculate_entropy(password)
    label = get_strength_label(entropy)
    
    return {
        "password": password,
        "entropy": entropy,
        "strength": label,
        "length": len(password)
    }