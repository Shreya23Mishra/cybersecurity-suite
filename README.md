# Password Strength Auditor & Breach Checker

A command-line cybersecurity tool that analyses passwords for real-world risk - mathematical strength, live breach exposure, and attacker behaviour patterns.

---

## The Problem

Most password checkers only count character types (uppercase, numbers, symbols) - a measure that is dangerously misleading. P@ssw0rd! looks "strong" by that logic, yet it is one of the very first guesses any real attacker's tool would try. Weak and reused passwords remain the leading cause of account breaches, with billions of real credentials already exposed in past data leaks. This tool measures actual cracking difficulty using entropy mathematics, checks every password against a live database of over 10 billion breached credentials, and models how a real attacker would approach it.

---

## How It Works

Every password has a measurable "search space" - the number of guesses an attacker would need to try before finding it. This is calculated using Shannon entropy, based on password length and the variety of character types used.

This auditor runs each password through four independent layers of analysis:

- Entropy scoring - mathematical strength in bits, converted into a Very Weak to Very Strong rating
- Breach detection - checks the password's SHA-1 hash against the HaveIBeenPwned API using k-anonymity, so the real password is never transmitted over the network
- Attack pattern detection - flags dictionary words, leet-speak substitutions, keyboard walks, name+year combinations, and repeated characters
- Brute-force estimation - calculates realistic cracking time on both a standard computer and a modern GPU rig

A risk-scoring engine combines all four signals into one overall rating with personalised recommendations for that specific password.

---

## Results

Tested against a 10-password sample set spanning common, moderate, and strong passwords:

- 8 of 10 sample passwords found in real breach data, some over 200 million times
- 3 of 10 rated Weak or Very Weak by entropy
- Correctly distinguished a complex-looking password as still risky due to a detectable Name+Year pattern - something character-count checkers would miss entirely

---

## Demo

```
$ python -m password_auditor.checker

Password : 123456
Length   : 6 characters
Entropy  : 19.93 bits
Strength : Very Weak

  BREACH ANALYSIS
  Breach Status      : DANGER - found 210,305,741 times

  ATTACK ANALYSIS
  Dictionary Attack  : Very Likely
  Credential Stuffing: Critical
  Brute Force (Basic): less than 1 second
  Brute Force (GPU)  : less than 1 second

  RISK RATING
  -> Critical
```

---

## How to Run

Install dependencies:

```
pip install -r requirements.txt
```

Run against the included sample passwords:

```
python -m password_auditor.checker
```

Run against your own password file (one per line):

```
python -m password_auditor.checker path/to/your/passwords.txt
```

---

## Project Structure

```
cybersecurity-suite/
password_auditor/
    entropy.py      Calculates entropy and strength rating
    hibp.py          Checks breaches via HaveIBeenPwned (k-anonymity)
    analyzer.py       Detects attack patterns, estimates brute-force time
    assessor.py       Calculates risk rating, generates recommendations
    reporter.py        Colour-coded terminal output
    checker.py         Coordinates the full audit pipeline
data/
    sample_passwords.txt
requirements.txt
```

---

## Technologies Used

- Python 3.12
- requests - HTTP communication with the HaveIBeenPwned API
- hashlib - SHA-1 hashing for k-anonymity breach checks
- re - regular expressions for attack pattern detection
- colorama - cross-platform coloured terminal output

---

## What I Learned

- Why entropy, not character variety, is the correct measure of password strength
- K-anonymity as a privacy-preserving technique for checking sensitive data against a third-party API
- REST API integration with proper error handling (timeouts, connection failures)
- Regular expressions for real-world pattern matching
- Modular Python architecture following the single responsibility principle
- Debugging real issues beyond syntax errors - stale bytecode caches, unsaved files silently diverging from disk, and function signature mismatches across files

---

## Limitations and Future Work

- Breach checking requires an internet connection and depends on a third-party API's availability
- Pattern detection currently covers common English-language patterns; could be extended to other languages
- Companion project in progress: an encrypted password vault (AES-256) for secure credential storage - turning this auditor's findings into an actual defensive tool
- Future: export full audit reports to PDF/CSV, optional ML-based guessability scoring beyond entropy alone