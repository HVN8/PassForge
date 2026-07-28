# PassForge

A Python GUI application for generating secure passwords and evaluating their complexity.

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

PassForge provides a comprehensive suite of tools to create, test, and analyze passwords. Below is a detailed breakdown of all available options and metrics:

### 1. Password Options (Customization)

* **Length Slider**: Adjust the desired length of your generated password (up to 16+ characters).
* **Character Sets**:
* **Uppercase letters (`A-Z`)**: Includes standard uppercase ASCII characters.
* **Lowercase letters (`a-z`)**: Includes standard lowercase ASCII characters.
* **Digits (`0-9`)**: Includes numbers from 0 to 9.
* **Space (` `)**: Allows spaces within the generated password for passphrase-style security.
* **Symbols (`!@#$...`)**: Adds special punctuation characters to increase complexity.
* **Brackets (`([{<`)**: Includes open/close parenthesis, brackets, and angle brackets.
* **Hyphen (`-`)** & **Underscore (`_`)**: Adds dashes or underscores.
* **Latin-1 (`Ä, µ, §...`)**: Extends the character pool to extended ASCII / Latin-1 characters for advanced security.


* **Smart Filtering Rules**:
* **Exclude similar characters (`i, l, 1, I, L, o, 0, O`)**: Removes visually confusing characters to avoid typos when typing manually.
* **No duplicate characters**: Ensures every character in the password appears only once.
* **No sequences (`abc, 789`)**: Prevents easily guessable consecutive keyboard patterns or alphabetic runs.
* **Don't start with a digit or symbol**: Guarantees the password begins with a letter, useful for systems with strict formatting rules.



---

### 2. Main Actions & Manual Testing

* **Generate Password**: Creates a fresh, secure password based on your selected options.
* **Interactive Text Input**: Allows you to type or paste any custom password directly into the field. The algorithm instantly evaluates whatever you enter in real time.
* **Copy**: Copies the current password to your clipboard with one click.
* **Generate 10 passwords to a file**: Batch mode that creates 10 random passwords matching your configuration and saves them directly to a text file.

---

### 3. Security Evaluation Engine

When a password is generated or manually typed, PassForge runs it through three distinct analysis methods to calculate an **Overall Evaluation Score (out of 10)** and warns you about common vulnerabilities:

* **Method 1: UIC (PasswordMeter / Heuristic Analysis)**
* Analyzes structural complexity based on character diversity, length, and positioning.
* Detects vulnerabilities such as repeated characters, sequential numbers/letters, dictionary-like patterns, or common weak phrases.


* **Method 2: Entropy Calculation**
* Measures the mathematical randomness of the password in **bits**.
* Shows the total size of the character pool used, indicating how unpredictable the combination is.


* **Method 3: Crack Time Estimation**
* Estimates the time required for a hacker to crack the password using brute-force dictionary attacks (ranging from "Instant" to "Centuries").
