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

Or download the standalone `.exe` file directly from the [Releases](https://www.google.com/search?q=https://github.com/HVN8/PassForge/releases) section. No Python required!

---

## 📖 Detailed Features & Interface Guide

PassForge is a desktop toolkit for creating and evaluating secrets - passwords, memorable passphrases, and PINs - built with Python and Tkinter. Rather than being a simple generator, it pairs three distinct generation modes with a live evaluation engine that scores whatever you generate (or type) in real time.

## Features & Interface Guide

PassForge is organized into three tabs - **Password**, **Memorable**, and **PIN** - each with its own generation options, sharing the same generate/copy/save controls and the same four-part evaluation panel. Below is a detailed breakdown of all available options and metrics.

### 1. Password Tab

Classic character-based generation with full control over the character pool.

- **Length Slider**: Choose a length from 4 to 50 characters.
- **Character Sets**:
  - Uppercase letters (`A-Z`) / Lowercase letters (`a-z`) / Digits (`0-9`)
  - Space (` `): For passphrase-style spacing.
  - Symbols (`!@#$...`): Adds special punctuation for complexity.
  - Brackets (`([{<`): Parentheses, brackets, and angle brackets.
  - Hyphen (`-`) & Underscore (`_`)
  - Latin-1 (`Ä, µ, §...`): Extended ASCII / Latin-1 characters.
- **Smart Filtering Rules**:
  - Exclude similar characters (`i, l, 1, I, L, o, 0, O`): Removes visually confusing characters.
  - No duplicate characters: Every character appears only once.
  - No sequences (`abc, 789`): Blocks consecutive keyboard or alphabetic runs.
  - Don't start with a digit or symbol.

### 2. Memorable Tab

Generates diceware-style passphrases from a curated, easy-to-picture word list (e.g. `Fjord-Cipher-Granola-Pangolin-Biscuit`) - far easier to remember and type than random characters, while remaining measurably strong.

- **Word Count Slider**: 4 to 20 words (default: 5).
- **Capitalize first letters**: Title-case each word.
- **Add a number**: Inserts a random two-digit filler at a random position in the sequence.
- **Random separator**: Swaps the default hyphen for a randomly chosen symbol.
- The word list is automatically filtered at startup so none of its entries can ever overlap with the common-password dictionary used elsewhere in the app - a generated passphrase is never unfairly penalized for "containing a common word."

### 3. PIN Tab

Generates numeric PINs for lock screens, safes, and similar use cases.

- **Digit Count Slider**: 4 to 20 digits (default: 6).
- **Secure by default**: No repeated digits and no runs like `1234`, up to the 10-digit ceiling secure mode allows (there are only 10 unique digits).
- **Easy-to-remember pattern (not secure)**: Drops those restrictions, allowing PINs with repeats like `0288`. Automatically switched on once the slider passes 10 digits, since a duplicate-free PIN isn't mathematically possible beyond that length.
- **Birth-date detection**: PINs matching a common date format (a bare year, day/month, month/year, or a full date) are automatically flagged as weak in the evaluation panel.

### 4. Main Actions & Manual Testing

Shared across all three tabs:

- **Generate**: Creates a new secret using the current tab's selected options.
- **Interactive Text Input**: Type or paste your own password, word combination, or PIN directly into the field - the evaluation engine scores it instantly, live, as you type. Input is filtered per tab (Password accepts any character, Memorable accepts letters/digits/hyphens, PIN accepts digits only).
- **Copy**: Copies the current value to your clipboard.
- **Generate 10 to a file**: Batch mode that saves 10 generated values - passwords, word combinations, or PINs, depending on the active tab - to a text file.

### 5. Security Evaluation Engine

Every generated or typed value is scored with an **Overall Evaluation** (out of 10) plus three independent methods, all updating live:

- **Method 1 - UIC (PasswordMeter / Heuristic Analysis)**: Scores structural complexity from character diversity, length, and positioning; penalizes repeated characters and sequential runs.
- **Method 2 - Entropy Calculation**: Measures randomness in bits. On the Password and PIN tabs this reflects the character pool in use; on the Memorable tab it's word-aware instead, crediting real entropy per recognized dictionary word rather than per letter, so long passphrases aren't misleadingly overrated.
- **Method 3 - Crack Time Estimation**: Estimates brute-force cracking time, from "Instant" to billions of years, derived directly from the entropy above.

The Overall Evaluation also applies mode-specific checks on top of the three methods:

- **Password**: Flags common dictionary passwords, keyboard patterns, name+year combos, and repeated/sequential runs - capping the score even when the raw stats look strong.
- **Memorable**: Skips the dictionary-word penalty (a passphrase is supposed to contain real words) and scores on genuine word-count entropy instead.
- **PIN**: Flags PINs that resemble birth dates.
