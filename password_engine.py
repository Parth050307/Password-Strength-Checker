
import math
import re

# Illustrative offline guessing rate.
# Actual guessing speeds vary depending on hardware and attack methods.
GUESSES_PER_SECOND = 1_000_000_000

COMMON_PASSWORDS = {
    "password",
    "password123",
    "12345678",
    "qwerty123",
    "admin123",
    "iloveyou",
    "welcome123",
    "abc123",
    "letmein"
}


def calculate_entropy(password):
    """Calculate theoretical password search-space entropy."""

    if not password:
        return 0.0, 0

    charset_size = 0

    if re.search(r"[a-z]", password):
        charset_size += 26

    if re.search(r"[A-Z]", password):
        charset_size += 26

    if re.search(r"[0-9]", password):
        charset_size += 10

    if re.search(r"[^A-Za-z0-9]", password):
        charset_size += 32

    if charset_size == 0:
        return 0.0, 0

    entropy = len(password) * math.log2(charset_size)

    return round(entropy, 2), charset_size


def estimate_crack_time(entropy):
    """
    Estimate average guessing time under an illustrative
    offline attack assumption.

    Assumes uniformly random passwords and 1 billion guesses
    per second. This is not a real-world prediction.
    """

    if entropy <= 0:
        return "Less than a second"

    log2_seconds = (
        entropy - 1 - math.log2(GUESSES_PER_SECOND)
    )

    if log2_seconds < math.log2(60):
        return "Less than a minute"

    units = [
        ("Years", 365.25 * 24 * 60 * 60),
        ("Days", 24 * 60 * 60),
        ("Hours", 60 * 60),
        ("Minutes", 60),
        ("Seconds", 1)
    ]

    for label, seconds_per_unit in units:

        log2_unit = math.log2(seconds_per_unit)

        if log2_seconds >= log2_unit:

            value = 2 ** (log2_seconds - log2_unit)

            if value >= 1_000_000:
                return f"More than 1 million {label}"

            return f"Approximately {value:.1f} {label.lower()}"

    return "Less than a minute"


def analyze_password(password):
    """Analyze password strength and return structured results."""

    if not password:
        return {
            "strength": "Not Rated",
            "score": 0,
            "entropy": 0.0,
            "charset_size": 0,
            "crack_time": "Not available",
            "suggestions": [
                "Enter a password to begin analysis."
            ],
            "warnings": []
        }

    score = 0
    suggestions = []
    warnings = []

    # Password quality checks
    checks = [
        (
            len(password) >= 12,
            "Use at least 12 characters."
        ),
        (
            bool(re.search(r"[A-Z]", password)),
            "Add uppercase letters."
        ),
        (
            bool(re.search(r"[a-z]", password)),
            "Add lowercase letters."
        ),
        (
            bool(re.search(r"[0-9]", password)),
            "Add numbers."
        ),
        (
            bool(re.search(r"[^A-Za-z0-9]", password)),
            "Add special characters."
        )
    ]

    for passed, message in checks:

        if passed:
            score += 1
        else:
            suggestions.append(message)

    # Common password detection
    if password.lower() in COMMON_PASSWORDS:

        warnings.append(
            "This is a commonly used password."
        )

        score = min(score, 1)

    # Repeated character detection
    if len(set(password)) <= 2 and len(password) >= 6:

        warnings.append(
            "Your password uses very few unique characters."
        )

    # Repeated sequence detection
    if re.search(r"(.)\1{3,}", password):

        warnings.append(
            "Your password contains repeated characters."
        )

    # Predictable sequence detection
    if re.search(
        r"(?i)(1234|2345|3456|4567|5678|6789|abcd|qwerty)",
        password
    ):

        warnings.append(
            "Your password contains a predictable sequence."
        )

    # Entropy calculation
    entropy, charset_size = calculate_entropy(password)

    # Final strength classification
    if warnings:
        strength = "Weak"

    elif score <= 2:
        strength = "Weak"

    elif score <= 4:
        strength = "Medium"

    else:
        strength = "Strong"

    # Crack-time estimate
    if warnings:

        crack_time = "Likely very quick to guess"

    else:

        crack_time = estimate_crack_time(entropy)

    if not suggestions and not warnings:

        suggestions.append(
            "Good password structure!"
        )

    return {
        "strength": strength,
        "score": score,
        "entropy": entropy,
        "charset_size": charset_size,
        "crack_time": crack_time,
        "suggestions": suggestions,
        "warnings": warnings
    }
