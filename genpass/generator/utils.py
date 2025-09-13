import secrets
import string

AMBIGUOUS = "Il1O0"


def generate_password(length=16, use_upper=True, use_digits=True, use_symbols=True, avoid_ambiguous=False):
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase if use_upper else ""
    digits = string.digits if use_digits else ""
    symbols = "!@#$%&*()-_=+[]{}<>?.,;:" if use_symbols else ""

    alphabet = lower + upper + digits + symbols
    if avoid_ambiguous:
        alphabet = ''.join(ch for ch in alphabet if ch not in AMBIGUOUS)

    if not alphabet:
        raise ValueError("Alphabet vide : réactive au moins un type de caractères")
    
    #garantir au moins un de chaque type demandé
    pw_chars = [secrets.choice(lower)]
    if use_upper: pw_chars.append(secrets.choice(upper))
    if use_digits: pw_chars.append(secrets.choice(digits))
    if use_symbols: pw_chars.append(secrets.choice(symbols))

    while len(pw_chars) < length:
        pw_chars.append(secrets.choice(alphabet))

    secrets.SystemRandom().shuffle(pw_chars)
    return ''.join(pw_chars[:length])

