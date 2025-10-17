# Required Libraries
import secrets, string

def generate_password(length: int = 12, strength: int = 2):
    # Accept strength as int or common string names and normalize to int 1-4
    if isinstance(strength, str):
        strength_str = strength.strip().lower()
        named = {
            "weak": 1,
            "medium": 2,
            "strong": 3,
            "very strong": 4,
            "very_strong": 4,
            "very-strong": 4,
            "verystrong": 4
        }
        if strength_str.isdigit():
            strength = int(strength_str)
        elif strength_str in named:
            strength = named[strength_str]
        else:
            raise ValueError("Invalid choice. Select between 1 and 4 "
            "or use names: weak, medium, strong, very strong.")

    # Character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols_basic = "!@#$%^&*()-_+"
    symbols_full = "!@#$%^&*()-_+[]{};:,.<>?/|\\"

    # Strength level selection
    if strength == 1:
        chars = lowercase + digits  # weak
    elif strength == 2:
        chars = lowercase + uppercase + digits  # medium
    elif strength == 3:
        chars = lowercase + uppercase + digits + symbols_basic  # strong
    elif strength == 4:
        chars = lowercase + uppercase + digits + symbols_full  # very strong
    else:
        raise ValueError("Invalid choice. Select between 1 and 4.")

    password = []

    # Ensure at least one of each type for strong levels
    if strength in [3, 4]:
        password = [
            secrets.choice(lowercase),
            secrets.choice(uppercase),
            secrets.choice(digits),
            secrets.choice(symbols_basic if strength == 3 else symbols_full),
        ]
        length -= 4

    # Fill remaining characters randomly
    password += [secrets.choice(chars) for _ in range(length)]

    # Shuffle for randomness
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


# --- User Interaction ---
print("=" * 65)
print("{:^65}".format("🔐 Random Password Generator"))
print("=" * 65)
print("""
                    Choose Password Strength
+------+----------------+---------------------------------------+
| Case | Strength Level | Included Characters                   |
+------+----------------+---------------------------------------+
|  1   | Weak           | Lowercase + Numbers                   |
|  2   | Medium         | Lowercase + Uppercase + Numbers       |
|  3   | Strong         | Letters + Numbers + Basic Symbols     |
|  4   | Very Strong    | Letters + Numbers + Extended Symbols  |
+------+----------------+---------------------------------------+
""")

try:
    choice = int(input("Enter case number (1-4): "))
    length = int(input("Enter desired password length (e.g. 12): "))

    password = generate_password(length, choice)
    print("\n✅ Generated Password:", password)
    print("=" * 65)

except ValueError as e:
    print("\n⚠️ Error:", e)
