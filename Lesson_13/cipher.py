"""Substitution cipher, frequency analysis, and manual guess history."""

from structures import BinarySearchTree, Queue, Stack


ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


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
        return self._transform(text, self._encrypt_table)

    def decrypt(self, text):
        return self._transform(text, self._decrypt_table)

    @staticmethod
    def _transform(text, table):
        characters = Queue()
        for character in text:
            characters.enqueue(character)

        transformed = []
        while not characters.is_empty():
            transformed.append(characters.dequeue().translate(table))
        return "".join(transformed)


class TextAnalyzer:
    @staticmethod
    def frequencies(text):
        counts = {}
        for letter in text.upper():
            if letter in ALPHABET:
                counts[letter] = counts.get(letter, 0) + 1
        total = sum(counts.values())
        if total == 0:
            return []

        tree = BinarySearchTree()
        for letter, count in counts.items():
            tree.insert((count, letter))
        return [
            (letter, count, count / total * 100)
            for count, letter in tree.inorder(reverse=True)
        ]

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
    def __init__(self):
        self.mapping = {}
        self.history = Stack()

    def suggest(self, ciphertext, reference_text):
        cipher_order = [
            letter for letter, _, _ in TextAnalyzer.frequencies(ciphertext)
        ]
        plain_order = [
            letter for letter, _, _ in TextAnalyzer.frequencies(reference_text)
        ]
        self.mapping = dict(zip(cipher_order, plain_order))
        return self.candidate(ciphertext)

    def set_mapping(self, cipher_letter, plain_letter):
        cipher_letter = cipher_letter.upper()
        plain_letter = plain_letter.upper()
        if cipher_letter not in ALPHABET or plain_letter not in ALPHABET:
            raise ValueError("Both guesses must be English letters A-Z.")

        self.history.push(self.mapping.copy())
        self.mapping = {
            letter: value
            for letter, value in self.mapping.items()
            if value != plain_letter or letter == cipher_letter
        }
        self.mapping[cipher_letter] = plain_letter

    def undo_mapping(self):
        if self.history.is_empty():
            return False
        self.mapping = self.history.pop()
        return True

    def candidate(self, ciphertext):
        guessed_mapping = self.mapping.copy()
        unused_plain_letters = iter(
            letter for letter in ALPHABET if letter not in guessed_mapping.values()
        )
        for letter in ALPHABET:
            if letter not in guessed_mapping:
                guessed_mapping[letter] = next(unused_plain_letters)

        guessed_key = "".join(guessed_mapping[letter] for letter in ALPHABET)
        candidate = SubstitutionCipher(guessed_key).decrypt(ciphertext)
        return guessed_key, candidate
