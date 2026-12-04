import getpass
import math
import re

COMMON_PASSWORDS = {
    "123456",
    "password",
    "123456789",
    "qwerty",
    "abc123",
    "password123",
    "admin",
    "letmein",
    "welcome",
    "iloveyou",
}


def estimate_crack_time(entropy):
    # Assumes an offline attacker testing 10 billion guesses per second
    guesses = 2**entropy
    seconds = guesses / 1e10

    if seconds < 1:
        return "Instant"
    elif seconds < 60:
        return f"{int(seconds)} seconds"
    elif seconds < 3600:
        return f"{int(seconds // 60)} minutes"
    elif seconds < 86400:
        return f"{int(seconds // 3600)} hours"
    elif seconds < 31536000:
        return f"{int(seconds // 86400)} days"
    else:
        years = int(seconds // 31536000)
        return (
            f"{years:,} years"
            if years < 1_000_000
            else "Millions of years"
        )


def analyze_password(password):
    if password.lower() in COMMON_PASSWORDS:
        return {
            "rating": "Critical Risk (Compromised)",
            "entropy": 0,
            "crack_time": "Instant",
            "feedback": [
                "This password appears on common breach lists. Never use it."
            ],
        }

    feedback = []
    pool_size = 0

    if len(password) < 12:
        feedback.append("Increase length to at least 12 characters.")
    if re.search(r"[a-z]", password):
        pool_size += 26
    else:
        feedback.append("Include lowercase letters (a-z).")

    if re.search(r"[A-Z]", password):
        pool_size += 26
    else:
        feedback.append("Include uppercase letters (A-Z).")

    if re.search(r"[0-9]", password):
        pool_size += 10
    else:
        feedback.append("Include numbers (0-9).")

    if re.search(r"[^a-zA-Z0-9]", password):
        pool_size += 32
    else:
        feedback.append("Include special symbols (!@#$%).")

    if re.search(r"(.)\1{2,}", password):
        feedback.append("Avoid repeating characters (e.g., 'aaa').")

    entropy = (
        round(len(password) * math.log2(pool_size), 2) if pool_size > 0 else 0
    )
    crack_time = estimate_crack_time(entropy)

    if entropy < 40:
        rating = "Weak"
    elif entropy < 60:
        rating = "Moderate"
    elif entropy < 80:
        rating = "Strong"
    else:
        rating = "Very Strong"

    return {
        "rating": rating,
        "entropy": entropy,
        "crack_time": crack_time,
        "feedback": feedback,
    }


if __name__ == "__main__":
    print("=== Cybersecurity Password Strength CLI ===")
    pwd = getpass.getpass("Enter password (input hidden): ")
    result = analyze_password(pwd)

    print(f"\nRating     : {result['rating']}")
    print(f"Entropy    : {result['entropy']} bits")
    print(f"Crack Time : {result['crack_time']}")
    if result["feedback"]:
        print("\nRecommendations:")
        for item in result["feedback"]:
            print(f"  - {item}")
