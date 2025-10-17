
# 🔐 Random Password Generator (Python)

A simple yet powerful **Random Password Generator** written in Python.  
It allows users to generate secure passwords of custom length and adjustable strength levels.

---

## Features

✅ Choose password **length** (any number you want)  
✅ Select from **4 strength levels** (Weak → Very Strong)  
✅ Supports **names or numbers** for strength (e.g., `3` or `"strong"`)  
✅ Automatically ensures strong passwords include **all character types**  
✅ Uses Python’s **`secrets`** module for cryptographically secure randomness  

---

## Strength Levels

| Case | Strength Level | Included Characters                           |
|:----:|:----------------|:----------------------------------------------|
| 1 | Weak | Lowercase + Numbers |
| 2 | Medium | Lowercase + Uppercase + Numbers |
| 3 | Strong | Letters + Numbers + Basic Symbols |
| 4 | Very Strong | Letters + Numbers + Extended Symbols |

---

## Usage

### Setup
Clone this repository:
```bash
git clone https://github.com/0PKunal/python-password-generator.git
```

Then change the directory:
```bash
cd python-password-generator
```

### Run the Script
Run directly from your terminal:
```bash
python random_pass_gen.py
````

Then follow the on-screen menu:

```
Enter case number (1-4): 4
Enter desired password length (e.g. 12): 16
```

Output:

```
✅ Generated Password: A7%fpY}rG2q_Lz#t
```

---

## Function Reference

### `generate_password(length: int = 12, strength: int | str = 2)`

Generates a password based on the given length and strength.

**Parameters:**

| Name       | Type         | Default | Description                                                                                |
| ---------- | ------------ | ------- | ------------------------------------------------------------------------------------------ |
| `length`   | `int`        | 12      | Length of the password                                                                     |
| `strength` | `int or str` | 2       | Password strength level (1–4) or names (`"weak"`, `"medium"`, `"strong"`, `"very strong"`) |

**Returns:**
`str` – Randomly generated password string.

---

## Example (Direct Function Call)

You can also import and use it in another Python file:

```python
from random_pass_gen import random_pass_gen

print(random_pass_gen(16, "very strong"))
print(random_pass_gen(10, 2))
```

---

## CLI User Interaction
```
=================================================================
                   🔐 Random Password Generator
=================================================================

                    Choose Password Strength
+------+----------------+---------------------------------------+
| Case | Strength Level | Included Characters                   |
+------+----------------+---------------------------------------+
|  1   | Weak           | Lowercase + Numbers                   |
|  2   | Medium         | Lowercase + Uppercase + Numbers       |
|  3   | Strong         | Letters + Numbers + Basic Symbols     |
|  4   | Very Strong    | Letters + Numbers + Extended Symbols  |
+------+----------------+---------------------------------------+

Enter case number (1-4): 4
Enter desired password length (e.g. 12): 12

✅ Generated Password: rZr{o9g9,%*A
=================================================================
```

---

##  Requirements

No external libraries required — works with standard **Python 3.x**
Uses:

* `secrets`
* `string`

---

## License

This project is open source and available under the [MIT License](LICENSE).

**MIT License** - Copyright (c) 2025 0PKunal

*Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions outlined in the [LICENSE](LICENSE) file.*

---
> **Note:** This README.md file was generated with the assistance of GitHub Copilot. While every effort has been made to ensure accuracy and clarity, there may still be minor errors or inconsistencies. Users are encouraged to review the content carefully and make any necessary adjustments.
---

<div align="center">
  <p>Made with ❤️ by <a href="https://github.com/0PKunal">0PKunal</a></p>
  <p>If this project helped you, please give it a ⭐️</p>
</div>