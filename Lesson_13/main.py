from pathlib import Path
from starter.structures import BinarySearchTree, Queue, Stack
ALPHABET = "АБВГҐДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯ"
KEY = ALPHABET[::-1]
DATA = Path(__file__).resolve().parent / "starter"

class SubstitutionCipher:
    def __init__(self, key):
        key = key.upper()
        if len(key) != len(ALPHABET) or set(key) != set(ALPHABET):
            raise ValueError("Ключ має містити всі 33 українські літери.")
        self.key = key
    def transform(self, text, source, target):
        table = str.maketrans(source + source.lower(), target + target.lower())
        queue = Queue()
        for letter in text:
            queue.enqueue(letter)
        result = []
        while not queue.is_empty():
            result.append(queue.dequeue().translate(table))
        return "".join(result)
    def encrypt(self, text):
        return self.transform(text, ALPHABET, self.key)
    def decrypt(self, text):
        return self.transform(text, self.key, ALPHABET)

class TextAnalyzer:
    def frequencies(self, text):
        counts = {}
        for char in text:
            letter = char.upper()
            if len(letter) == 1 and letter in ALPHABET:
                counts[letter] = counts.get(letter, 0) + 1
        if not counts:
            raise ValueError("У тексті немає українських літер.")
        tree = BinarySearchTree()
        for letter, count in counts.items():
            tree.insert((count, letter))
        return tree.inorder(reverse=True)

class FrequencyCracker:
    def __init__(self):
        self.history = Stack()
        self.mapping = {}
    def suggest(self, ciphertext, reference):
        analyzer = TextAnalyzer()
        cipher_order = [letter for _, letter in analyzer.frequencies(ciphertext)]
        plain_order = [letter for _, letter in analyzer.frequencies(reference)]
        cipher_order += [letter for letter in ALPHABET if letter not in cipher_order]
        plain_order += [letter for letter in ALPHABET if letter not in plain_order]
        self.mapping = dict(zip(cipher_order, plain_order))

    def candidate(self, text):
        key = "".join(next(c for c in ALPHABET if self.mapping[c] == p)
                      for p in ALPHABET)
        return SubstitutionCipher(key).decrypt(text)

    def swap(self, first, second):
        if len(first) != 1 or len(second) != 1 or first not in ALPHABET or second not in ALPHABET:
            raise ValueError("Введіть дві українські літери.")
        self.history.push(self.mapping.copy())
        self.mapping[first], self.mapping[second] = self.mapping[second], self.mapping[first]

    def undo(self):
        if self.history.is_empty():
            return False
        self.mapping = self.history.pop()
        return True

if __name__ == "__main__":
    cipher = SubstitutionCipher(KEY)
    message = (DATA / "message.txt").read_text(encoding="utf-8")
    reference = (DATA / "stats_text.txt").read_text(encoding="utf-8")
    ciphertext = (DATA / "ciphertext.txt").read_text(encoding="utf-8")
    print("Шифрування:", cipher.encrypt(message))
    print("Перевірка:", cipher.decrypt(cipher.encrypt(message)) == message)
    print("Частоти:", TextAnalyzer().frequencies(reference)[:10])
    cracker = FrequencyCracker()
    cracker.suggest(ciphertext, reference)
    print("Кандидат:", cracker.candidate(ciphertext))
