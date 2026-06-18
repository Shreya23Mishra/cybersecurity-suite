import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from password_auditor.entropy import analyze_password
from password_auditor.hibp import check_breach
from password_auditor.reporter import print_header, print_result, print_summary
from password_auditor.analyzer import analyze
from password_auditor.assessor import assess


def load_passwords(filepath):
    if not os.path.exists(filepath):
        print(f"Error: File not found — {filepath}")
        sys.exit(1)

    with open(filepath, "r") as file:
        passwords = [line.strip() for line in file if line.strip()]

    return passwords


def run_audit(filepath):
    passwords = load_passwords(filepath)

    print_header()

    total = len(passwords)
    breached_count = 0
    weak_count = 0
    safe_count = 0

    for password in passwords:
        result = analyze_password(password)
        breach_count, error = check_breach(password)
        analysis = analyze(password, result["entropy"], breach_count)
        assessment = assess(password, result, breach_count, analysis)

        is_breached = breach_count and breach_count> 0
        is_weak = result["strength"] in ["Very Weak", "Weak"]
        
        if is_breached:
            breached_count += 1

        if is_weak:
            weak_count += 1
            
        if not is_breached and not is_weak:
            safe_count += 1

        print_result(result, breach_count, error, analysis, assessment)

    print_summary(total, breached_count, weak_count, safe_count)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        filepath = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            "data", "sample_passwords.txt"
        )
    else:
        filepath = sys.argv[1]

    run_audit(filepath)