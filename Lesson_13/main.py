"""Educational monoalphabetic substitution cipher and frequency analysis."""

import argparse
from collections import Counter
from pathlib import Path


ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LESSON_DIR = Path(__file__).resolve().parent


class SubstitutionCipher:
    def __init__(self, key):
        key = key.upper()
        if len(key) != len(ALPHABET) or set(key) != set(ALPHABET):
            raise ValueError("The key must contain every English letter exactly once.")
        self.key = key
        self._encrypt_table = str.maketrans(
            ALPHABET + ALPHABET.lower(), key + key.lower()
        )
        self._decrypt_table = str.maketrans(
            key + key.lower(), ALPHABET + ALPHABET.lower()
        )

    def encrypt(self, text):
        return text.translate(self._encrypt_table)

    def decrypt(self, text):
        return text.translate(self._decrypt_table)


class TextAnalyzer:
    @staticmethod
    def frequencies(text):
        counts = Counter(letter for letter in text.upper() if letter in ALPHABET)
        total = sum(counts.values())
        if total == 0:
            return []
        return sorted(
            (
                (letter, count, count / total * 100)
                for letter, count in counts.items()
            ),
            key=lambda row: (-row[1], row[0]),
        )

    @staticmethod
    def print_frequencies(text, title):
        print(title)
        rows = TextAnalyzer.frequencies(text)
        if not rows:
            print("No English letters found.")
            return
        for letter, count, percent in rows:
            print(f"{letter}: {count:>4} ({percent:5.1f}%)")


class FrequencyCracker:
    @staticmethod
    def crack(ciphertext, reference_text):
        cipher_order = [
            letter
            for letter, _, _ in TextAnalyzer.frequencies(ciphertext)
        ]
        plain_order = [
            letter
            for letter, _, _ in TextAnalyzer.frequencies(reference_text)
        ]

        # Match the most common letters, then complete a one-to-one key.
        guessed_mapping = dict(zip(cipher_order, plain_order))
        unused_plain_letters = iter(
            letter for letter in ALPHABET if letter not in guessed_mapping.values()
        )
        for letter in ALPHABET:
            if letter not in guessed_mapping:
                guessed_mapping[letter] = next(unused_plain_letters)

        guessed_key = "".join(guessed_mapping[letter] for letter in ALPHABET)
        candidate = SubstitutionCipher(guessed_key).decrypt(ciphertext)
        return guessed_key, candidate


def main():
    parser = argparse.ArgumentParser(
        description="Learn substitution ciphers and frequency analysis."
    )
    parser.add_argument("mode", choices=("stats", "encrypt", "crack"))
    parser.add_argument(
        "--key",
        help="26-letter substitution key (required for encrypt mode)",
    )
    args = parser.parse_args()

    if args.mode == "stats":
        text = (LESSON_DIR / "stats_text.txt").read_text(encoding="utf-8")
        TextAnalyzer.print_frequencies(text, "Reference text frequencies:")
    elif args.mode == "encrypt":
        if not args.key:
            parser.error("encrypt mode requires --key")
        try:
            cipher = SubstitutionCipher(args.key)
        except ValueError as error:
            parser.error(str(error))
        message = (LESSON_DIR / "message.txt").read_text(encoding="utf-8")
        encrypted = cipher.encrypt(message)
        output_path = LESSON_DIR / "encrypted.txt"
        output_path.write_text(encrypted, encoding="utf-8")
        print(f"Encrypted message saved to {output_path.name}:")
        print(encrypted)
    else:
        ciphertext = (LESSON_DIR / "ciphertext.txt").read_text(encoding="utf-8")
        reference_text = (LESSON_DIR / "stats_text.txt").read_text(
            encoding="utf-8"
        )
        TextAnalyzer.print_frequencies(ciphertext, "Ciphertext frequencies:")
        key, candidate = FrequencyCracker.crack(ciphertext, reference_text)
        print(f"\nFrequency-based key guess: {key}")
        print("Candidate plaintext:")
        print(candidate)


if __name__ == "__main__":
    main()
