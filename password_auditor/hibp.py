import hashlib
import requests

def check_breach(password):
    
    sha1_password = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    
    prefix = sha1_password[:5]
    suffix = sha1_password[5:]
    
    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    
    try:
        response = requests.get(url, timeout = 5)
        response.raise_for_status()
        
    except requests.exceptions.ConnectionError:
        return None, "No internet connection"
    except requests.exceptions.Timeout:
        return None, "Request timed out"
    except requests.exceptions.HTTPError as e:
        return None, f"API error: {e}"
    
    hashes= response.text.splitlines()
    
    for line in hashes:
        returned_suffix, count = line.split(":")
        if returned_suffix == suffix:
            return int(count), None
        
    return 0, None