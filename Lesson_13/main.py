"""Command-line entry point for the substitution-cipher lesson."""

import argparse
from pathlib import Path

from cipher import FrequencyCracker, SubstitutionCipher, TextAnalyzer


LESSON_DIR = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(
        description="Learn substitution ciphers and frequency analysis."
    )
    parser.add_argument("mode", choices=("stats", "encrypt", "crack"))
    parser.add_argument(
        "--key",
        help="26-letter substitution key (required for encrypt mode)",
    )
    parser.add_argument(
        "--interactive",
        action="store_true",
        help="allow manual letter guesses and undo while cracking",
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
        cracker = FrequencyCracker()
        key, candidate = cracker.suggest(ciphertext, reference_text)
        print(f"\nFrequency-based key guess: {key}")
        print("Candidate plaintext:")
        print(candidate)
        if args.interactive:
            interactive_crack(cracker, ciphertext)


def interactive_crack(cracker, ciphertext):
    print("\nEnter a mapping like X=E, U to undo, or Enter to finish.")
    while True:
        answer = input("Guess: ").strip().upper()
        if not answer:
            return
        if answer == "U":
            if not cracker.undo_mapping():
                print("There is no guess to undo.")
        elif len(answer) == 3 and answer[1] == "=":
            try:
                cracker.set_mapping(answer[0], answer[2])
            except ValueError as error:
                print(error)
                continue
        else:
            print("Use the format X=E, U, or Enter.")
            continue
        key, candidate = cracker.candidate(ciphertext)
        print(f"Key guess: {key}")
        print(candidate)


if __name__ == "__main__":
    main()
