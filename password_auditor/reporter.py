from colorama import init, Fore, Style

init(autoreset=True)


def print_header():
    print(Fore.CYAN + "=" * 60)
    print(Fore.CYAN + "       PASSWORD STRENGTH AUDITOR & BREACH CHECKER")
    print(Fore.CYAN + "=" * 60)
    print()


def get_strength_color(strength):
    if strength == "Very Weak":
        return Fore.RED
    elif strength == "Weak":
        return Fore.MAGENTA
    elif strength == "Moderate":
        return Fore.YELLOW
    elif strength == "Strong":
        return Fore.CYAN
    else:
        return Fore.GREEN


def get_risk_color(risk):
    if risk == "Critical":
        return Fore.RED
    elif risk == "High":
        return Fore.MAGENTA
    elif risk == "Medium":
        return Fore.YELLOW
    else:
        return Fore.GREEN


def print_result(result, breach_count, error, analysis, assessment):
    password = result["password"]
    entropy = result["entropy"]
    strength = result["strength"]
    length = result["length"]

    patterns = analysis["patterns"]
    brute_force = analysis["brute_force"]
    dictionary_attack = analysis["dictionary_attack"]
    credential_stuffing = analysis["credential_stuffing"]

    risk_rating = assessment["risk_rating"]
    recommendations = assessment["recommendations"]

    strength_color = get_strength_color(strength)
    risk_color = get_risk_color(risk_rating)

    print(Fore.WHITE + f"Password : {password}")
    print(Fore.WHITE + f"Length   : {length} characters")
    print(Fore.WHITE + f"Entropy  : {entropy} bits")
    print(strength_color + f"Strength : {strength}")

    print()
    print(Fore.CYAN + "  BREACH ANALYSIS")
    if error:
        print(Fore.YELLOW + f"  Breach Status      : Could not check — {error}")
    elif breach_count == 0:
        print(Fore.GREEN + "  Breach Status      : SAFE — not found in any known breach")
    else:
        print(Fore.RED + f"  Breach Status      : DANGER — found {breach_count:,} times")

    print()
    print(Fore.CYAN + "  ATTACK ANALYSIS")
    print(Fore.WHITE + f"  Dictionary Attack  : {dictionary_attack}")
    print(Fore.WHITE + f"  Credential Stuffing: {credential_stuffing}")
    print(Fore.WHITE + f"  Brute Force (Basic): {brute_force['basic_computer']}")
    print(Fore.WHITE + f"  Brute Force (GPU)  : {brute_force['modern_computer']}")

    print()
    print(Fore.CYAN + "  PATTERNS DETECTED")
    for pattern in patterns:
        print(Fore.WHITE + f"  → {pattern}")

    print()
    print(Fore.CYAN + "  RISK RATING")
    print(risk_color + f"  → {risk_rating}")

    print()
    print(Fore.CYAN + "  RECOMMENDATIONS")
    for rec in recommendations:
        print(Fore.WHITE + f"  • {rec}")

    print()
    print(Fore.CYAN + "-" * 60)
    print()


def print_summary(total, breached, weak, safe):
    print(Fore.CYAN + "=" * 60)
    print(Fore.CYAN + "                      SUMMARY")
    print(Fore.CYAN + "=" * 60)
    print(Fore.WHITE  + f"Total passwords scanned : {total}")
    print(Fore.RED    + f"Breached passwords      : {breached}")
    print(Fore.YELLOW + f"Weak passwords          : {weak}")
    print(Fore.GREEN  + f"Safe passwords          : {safe}")
    print(Fore.CYAN + "=" * 60)