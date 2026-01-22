#!/usr/bin/env python3
"""
Week1 Lab1 Cryptographic Demo - All-in-one interactive script
- Task 1: Caesar brute-force on given sentence ciphertext
- Task 2: Caesar brute-force on short ciphertext + anagram hint
- Task 3: Base64 -> XOR decrypt using recovered passphrase ("secure")
"""

import base64
import string
from itertools import cycle

# ====== Assignment inputs (DO NOT CHANGE) ======
TASK1_CIPHERTEXT = "Hvs Eiwqy Pfckb Tcl Xiadg Cjsf Hvs Zonm Rcu."
TASK2_STEP1_CIPHERTEXT = "mznxpz"
TASK3_B64_CIPHERTEXT = "Jw0KBlIMAEUXHRdFKyoxVRENEgkPEBwCFkQ="

# ====== Caesar helpers ======
UPPER = string.ascii_uppercase
LOWER = string.ascii_lowercase


def caesar_shift(text: str, shift: int) -> str:
    """Shift letters by 'shift' positions. Preserves case. Non-letters unchanged."""
    out = []
    for ch in text:
        if ch in UPPER:
            idx = UPPER.index(ch)
            out.append(UPPER[(idx + shift) % 26])
        elif ch in LOWER:
            idx = LOWER.index(ch)
            out.append(LOWER[(idx + shift) % 26])
        else:
            out.append(ch)
    return "".join(out)


def caesar_bruteforce(ciphertext: str) -> list[tuple[int, str]]:
    """Return list of (shift_used_for_decrypt, plaintext_candidate)."""
    return [(s, caesar_shift(ciphertext, -s)) for s in range(26)]


def print_caesar_results(results: list[tuple[int, str]]) -> None:
    for s, txt in results:
        print(f"Shift {s:2d}: {txt}")


# ====== XOR helpers ======
def xor_repeating(data: bytes, key: bytes) -> bytes:
    """XOR data with repeating key bytes."""
    return bytes(b ^ k for b, k in zip(data, cycle(key)))


def xor_decrypt_base64(b64_text: str, key_text: str) -> bytes:
    """Decode Base64 -> XOR decrypt using repeating key."""
    cipher_bytes = base64.b64decode(b64_text)
    return xor_repeating(cipher_bytes, key_text.encode("utf-8"))


# ====== Task runners ======
def run_task1() -> None:
    print("\n=== TASK 1: Caesar brute-force (sentence) ===")
    print("Ciphertext:")
    print(TASK1_CIPHERTEXT)
    print("\nBruteforce outputs:")
    results = caesar_bruteforce(TASK1_CIPHERTEXT)
    print_caesar_results(results)
    print("\nTip: The readable English sentence appears at Shift 14.")


def run_task2_step1() -> None:
    print("\n=== TASK 2 (Step 1): Caesar brute-force (short text) ===")
    print("Ciphertext:", TASK2_STEP1_CIPHERTEXT)
    results = caesar_bruteforce(TASK2_STEP1_CIPHERTEXT)
    print("\nBruteforce outputs:")
    print_caesar_results(results)
    print("\nExpected readable result: Shift 21 -> rescue")


def run_task2_step2_anagram() -> None:
    print("\n=== TASK 2 (Step 2): Anagram -> passphrase ===")
    print("From Step 1, the meaningful word is: rescue")
    print("Assignment hint: it's an anagram of a fundamental crypto concept.")
    print("\nRecovered passphrase: secure")


def run_task3_xor() -> None:
    print("\n=== TASK 3: Base64 -> XOR decrypt ===")
    print("Base64 Ciphertext:")
    print(TASK3_B64_CIPHERTEXT)

    passphrase = "secure"  # recovered from Task 2 Step 2
    plain_bytes = xor_decrypt_base64(TASK3_B64_CIPHERTEXT, passphrase)

    print("\nPassphrase used:", passphrase)
    print("\nDecrypted output:")
    try:
        print(plain_bytes.decode("utf-8"))
    except UnicodeDecodeError:
        print("[Non-UTF8 plaintext]")
        print("HEX:", plain_bytes.hex())
        printable = "".join(chr(b) if 32 <= b <= 126 else "." for b in plain_bytes)
        print("PRINTABLE:", printable)


def run_all() -> None:
    run_task1()
    run_task2_step1()
    run_task2_step2_anagram()
    run_task3_xor()


# ====== Menu ======
def menu() -> None:
    while True:
        print("\n==============================")
        print(" Crypto Demo Menu")
        print("==============================")
        print("1) Task 1: Caesar brute-force (sentence)")
        print("2) Task 2 Step 1: Caesar brute-force (short text)")
        print("3) Task 2 Step 2: Anagram -> passphrase")
        print("4) Task 3: XOR decrypt (Base64 -> XOR)")
        print("5) Run ALL tasks in order")
        print("0) Exit")
        choice = input("Select an option: ").strip()

        if choice == "1":
            run_task1()
        elif choice == "2":
            run_task2_step1()
        elif choice == "3":
            run_task2_step2_anagram()
        elif choice == "4":
            run_task3_xor()
        elif choice == "5":
            run_all()
        elif choice == "0":
            print("Bye.")
            return
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    menu()
