def calculate_risk_rating(entropy, breach_count, patterns, dictionary_attack):
    
    score = 0
    
    if entropy < 28:
        score += 40
    elif entropy < 36:
        score += 30
    elif entropy < 60:
        score += 20
    elif entropy < 128:
        score += 10
    else:
        score += 0
        
    if breach_count is None:
        score += 0
    elif breach_count == 0:
        score += 0
    elif breach_count < 1000:
        score += 15
    elif breach_count < 1000000:
        score += 25
    else:
        score += 40
        
    if dictionary_attack == "Very Likely":
        score += 20
    elif dictionary_attack == "Likely":
        score += 10
        
    no_pattern_found = all(
        "No common patterns detected" in p for p in patterns
    )
    
    if not no_pattern_found:
        score += 10
    
    if score >= 70:
        return "Critical"
    elif score >= 50:
        return "High"
    elif score >= 30:
        return "Medium"
    else:
        return "Low"
    

def generate_recommendations(password, entropy, breach_count, strength, patterns, dictionary_attack):
    
    recommendations = []
    
    if breach_count and breach_count > 0:
        recommendations.append("Change this password immediately - it has appeared in known data breaches.")
        
    if entropy < 60:
        recommendations.append("Make your password longer - aim for at least 16 characters.")
        
    if entropy < 36:
        recommendations.append("Use a mix of uppercase, lowercase, numbers, and symbols to increase complexity.")
        
    has_leet = any("Leet speak" in p for p in patterns)
    has_common = any("Common word" in p for p in patterns)
    has_name_year = any("Name + Year" in p for p in patterns)
    has_keyboards = any("Keyboard walk" in p for p in patterns)
    has_repeat = any("Repeated" in p for p in patterns)
    has_year = any("Year pattern" in p for p in patterns)
    
    if has_common or has_leet:
        recommendations.append("Avoid using common words or phrases, even with substitutions — hackers check these automatically")
        
    if has_name_year:
        recommendations.append("Avoid usingnames and years together — these are among the first combinations hackers try")
        
    if has_keyboards:
        recommendations.append("Avoid keyboard walks like qwerty or asdfgh — they are in every hacker dictionary")
        
    if has_repeat:
        recommendations.append("Avoid repeated characters like aaa or 111 — they reduce entropy significantly")
        
    if has_year:
        recommendations.append("Avoid using years in your password — birth years and current years are always tried first")
        
    if dictionary_attack == "Very Likely":
        recommendations.append("This password is highly vulnerable to dictionary attacks — replace it entirely")
        
    if len(password) < 12:
        recommendations.append("Use a passphrase — four random words joined together are long and easy to remember")
        
    recommendations.append("Enable two-factor authentication (2FA) on this account for an extra layer of security")
    
    if breach_count and breach_count > 100000:
        recommendations.append("This password is extremely common — assume attackers already have it in their lists")
    
    return recommendations

def assess(password, result, breach_count, analysis):
    entropy = result["entropy"]
    strength = result["strength"]
    patterns = analysis["patterns"]
    dictionary_attack = analysis["dictionary_attack"]
    
    risk_rating = calculate_risk_rating(
        entropy, breach_count, patterns, dictionary_attack)
    
    recommendations = generate_recommendations(
        password, entropy, breach_count, strength, patterns, dictionary_attack)
    
    return {
        "risk_rating": risk_rating,
        "recommendations": recommendations
            
    }
    