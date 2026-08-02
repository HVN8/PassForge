# PassForge

The Ultimate Password Generator & Complexity Evaluator - PassForge is a feature-rich Python GUI application designed for generating ultra-secure passwords, PINs, and memorable passphrases while evaluating their cryptographic strength in real time.

---

## 🚀 Installation

```bash
pip install passforge-gui

```

---

## 💻 Usage

After installation, simply run the application from your terminal:

```bash
passforge

```

Or download the standalone `.e<img width="1000" height="840" alt="PassForge_Password_Tab_Screenshot" src="https://github.com/user-attachments/assets/de7f4cf0-3989-40f1-abde-898a35a1a31c" />
xe` file directly from the [Releases](https://www.google.com/search?q=https://github.com/HVN8/PassForge/releases) section. No Python required!

---

# Overview

PassForge is a desktop password toolkit built with Python and Tkinter. It generates strong passwords, memorable passphrases, and PINs, then evaluates whatever you generate (or type in yourself) using three independent scoring methods plus a real-world weak-pattern detector - all running entirely offline.

## Generation modes

**Password** - Character-based random passwords.
- Length: 4 - 50 characters (slider)
- Character sets: uppercase, lowercase, digits, hyphen, underscore, space, symbols (`!"#$%&'*+,./:;=?@^~`), brackets (`[]{}()<>`), and Latin-1 accented characters (`Ä ö ü ß µ § © ® ±` etc.)
- Exclude visually similar characters (`i I 1 l L o 0 O`)
- No duplicate characters
- No sequential runs (`abc`, `789`)
- Don't start with a digit or symbol
- Every checked category is guaranteed to appear at least once in the result

**Memorable** - Word-based passphrases (e.g. `Nougat-Mercury-Filter-Pretzel-Mosaic`).
- 4 - 20 words, drawn from a curated ~450-word list of common, easy-to-picture nouns
- The word list is automatically filtered so it can never contain (or embed) anything from the common-password dictionary, guaranteeing generated passphrases are never flagged as "weak" by the pattern detector
- Optional: capitalize first letters, insert a random 2-digit number, use a random separator character instead of a hyphen

**PIN** - Numeric PINs.
- 4 - 20 digits
- Secure mode (default): no repeated digits, no simple ascending/descending runs - supports up to 10 digits, since that's every unique digit 0–9
- Easy-to-remember mode: no restrictions (explicitly labeled "not secure")

**Manual entry** - You can also type or paste any existing password into the field to run it through the full evaluation suite without generating anything.

## Strength evaluation

Every generated or typed value is scored four ways simultaneously:

1. **Overall Evaluation** - a weighted composite (0–10) combining the three methods below, *unless* the value matches a known weak pattern (see below), in which case it's forced to 1/10 regardless of its mathematical score.
2. **Method 1 - UIC/PasswordMeter**: a heuristic 0–100% score based on character variety, placement, repetition, and sequences (see the point breakdown above).
3. **Method 2 - Entropy**: Shannon entropy in bits, calculated from the actual character pool in use (26/52/62/80+ symbols depending on what's present).
4. **Method 3 - Crack time**: estimated brute-force time assuming 100 billion guesses/second, formatted from seconds up to "× 10^n years" for astronomically large results.

### Weak-pattern detection

Independent of the math above, every password/PIN is checked against:
- A dictionary of thousands of common passwords (RockYou/HaveIBeenPwned-style lists, common names, and their typical numeric/symbol suffixes - `password123`, `password2024`, etc.)
- Leetspeak-normalized variants of that dictionary (`p4ssw0rd` → `password`)
- Dictionary words embedded anywhere inside a longer string, not just exact matches
- Keyboard-adjacency walks (`qwerty`, `asdfgh`)
- "Word + year" patterns (`david<img width="1000" height="840" alt="PassForge_Password_Tab_Screenshot" src="https://github.com/user-attachments/assets/8f78b07e-d427-422a-90ea-77539ad3e911" />
1998`)
- Pure alphabetic/numeric sequences (`abcde`, `98765`)
- Repeated character blocks (`abcabc`, `1212`)
- For PINs specifically: whether the digits read as a plausible birth date (day/month, month/year, full date, etc.)

Any match overrides the composite score to 1/10 - this is what catches passwords that look statistically strong (long, mixed-case, symbols) but are still trivially guessable in practice.

## Other features

- **Batch export** - generate 10 passwords/passphrases/PINs at once and save them to a text file.
- **Copy to clipboard** with visual confirmation.
- **Cryptographically secure generation** - uses Python's `secrets` module (CSPRNG) throughout, never `random`.
- **Fully offline** - nothing typed or generated ever leaves the machine; there's no network activity at all.
- **Live re-evaluation** - typing directly into the display field re-scores in real time using the same engine as generation.
