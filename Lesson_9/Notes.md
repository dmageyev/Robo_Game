# Lesson 9. Стеки. Черги

---

## 👀 Мета

* Познайомитись з просунутими послідовними структурами даних.
* Розглянути їх будову та застосування.
* Навчитись імплементувати їх з нуля.

---

## 🔧 Технічне завдання

Використовуючи ООП, створити класи стеку та черги. Застосувати їх практично, виконавши самостійні завдання.

---

## 🔍 Повторення

* **Стек (Stack)** — структура даних із принципом **LIFO** (Last In – First Out).
  * **Push** — операція додавання елемента на верх стеку.
  * **Pop** — операція видалення верхнього елемента зі стеку.
  * **Peek (Top)** — перегляд верхнього елемента без видалення.
  * **Stack Overflow** — помилка при переповненні стеку.
  * **Call Stack** — стек викликів функцій у програмі.
* **Черга (Queue)** — структура даних із принципом **FIFO** (First In – First Out).
  * **Enqueue** — операція додавання елемента у кінець черги.
  * **Dequeue** — операція видалення елемента з початку черги.
  * **Front (Head)** — перший елемент у черзі.
  * **Rear (Tail)** — останній елемент у черзі.

---

## 🤖 Хід роботи

1. Створити новий проєкт або `venv` в PyCharm.
2. Створити відповідні теки та файли:

```text
Lesson-9/
├── stack.py
├── stack_task.py
├── queue.py
└── queue_task.py
```

---

### 1. Реалізація стеку (`stack.py`)

У файлі `stack.py` реалізувати простий стек на базі зв’язного списку.

> **Стек** — це структура даних, де елементи додаються і видаляються за принципом **LIFO** (Last In – First Out). Це означає, що останній доданий елемент виходить першим.  
> 
> Стек дозволяє контролювати порядок обробки елементів у зворотному порядку. Це зручна структура для тимчасового зберігання даних, коли порядок важливий. Стек працює тільки з верхнім елементом — доступ до середини або кінця відсутній без зняття елементів зверху.

#### Приклади застосування:
* Відкат дій (Undo/Redo) в текстових редакторах і графічних програмах.
* Виклики функцій і рекурсія (стек викликів).
* Обхід дерев і графів.
* Перевірка правильності дужок у виразах.
* Обробка даних у зворотному порядку (реверс рядка, числа).

---

#### Поняття Вузла (Node)
**Нода** — один елемент стеку. Вона може мати будь-який потрібний набір значень, але обов’язково має «вказівник» на наступний чи попередній елемент (або одразу на два).

Сама робота з нодами у зв’язних списках залежить від завдання. У даному випадку ми створимо список-стек LIFO.

#### Код модуля `stack.py`:

```python
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if not self.top:
            return None
        value = self.top.value
        self.top = self.top.next
        return value

    def peek(self):
        return self.top.value if self.top else None

    def is_empty(self):
        return self.top is None

    def display(self):
        current = self.top
        print("--------")
        while current:
            print(current.value, end="\n")
            current = current.next
        print("--------\n")


# Перевірка роботи стеку
if __name__ == "__main__":
    stack = Stack()
    stack.push(10)
    stack.push(20)
    stack.push(30)
    stack.display()
    print("POP:", stack.pop())
    stack.display()
```

---

### 2. Практичне завдання зі стеком (`stack_task.py`)

У файлі `stack_task.py` виконати наступне завдання:
* Використовуючи створений клас стеку, створити клас `MoneyPile`.
* Програма має нескінченно намагатись покласти або забрати «купюру» з «гори грошей».
* «Гора грошей» мусить мати максимальну кількість купюр (ємність).

#### Код модуля `stack_task.py`:

```python
import random
import time
from stack import Stack


class MoneyPile:
    def __init__(self):
        self.capacity = 5
        self.pile_stack = Stack()

    def put_money(self, nominal):
        if self.capacity > 0:
            self.pile_stack.push(nominal)
            self.capacity -= 1
        else:
            print("Stack is full!")

    def get_money(self):
        if not self.pile_stack.is_empty():
            self.capacity += 1
            nominal_got = self.pile_stack.pop()
            print("Got money of nominal: ", nominal_got)
        else:
            print("No money(")


if __name__ == "__main__":
    pile = MoneyPile()

    while True:
        if random.randint(0, 1):
            print("Put some money!")
            pile.put_money(random.choice([5, 10, 20, 50, 100, 200]))
        else:
            print("Trying to get some money!")
            pile.get_money()

        pile.pile_stack.display()
        time.sleep(1)
```

---

### 3. Реалізація черги (`queue.py`)

У файлі `queue.py` реалізувати просту чергу на базі зв’язного списку.

> **Черга** — це структура даних, де елементи обробляються за принципом **FIFO** (First In – First Out). Перший доданий елемент буде першим, який буде видалений.
> 
> Черга дозволяє контролювати порядок обробки елементів у прямому порядку. Вона потрібна там, де важливо зберегти порядок надходження і не втратити порядок обробки. Доступний тільки початок (`front`) і кінець (`rear`). Всі операції виконуються за $\mathcal{O}(1)$, якщо відомі обидва кінці.

#### Приклади застосування:
* Обробка завдань у порядку надходження (Job queue).
* Буферизація даних (наприклад, друк на принтері).
* Серверні черги запитів (Requests queue).

#### Код модуля `queue.py`:

```python
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, value):
        new_node = Node(value)
        if not self.rear:
            self.front = self.rear = new_node
            return
        self.rear.next = new_node
        self.rear = new_node

    def dequeue(self):
        if not self.front:
            return None
        value = self.front.value
        self.front = self.front.next
        if not self.front:
            self.rear = None
        return value

    def is_empty(self):
        return self.front is None

    def display(self):
        current = self.front
        while current:
            print(current.value, end=" -> ")
            current = current.next
        print("END")


# Перевірка роботи черги
if __name__ == "__main__":
    queue = Queue()
    queue.enqueue(10)
    queue.enqueue(20)
    queue.enqueue(30)
    queue.display()
    print("dequeue:", queue.dequeue())
    queue.display()
```

*Примітка:* У даному випадку нам потрібно знати початок та кінець списку. Початок — для додавання нового елементу списку, кінець — відповідно для видалення (або навпаки, залежно від реалізації).

---

### 4. Практичне завдання з чергою (`queue_task.py`)

У файлі `queue_task.py` виконати наступне завдання:
* Використовуючи клас `Queue`, створити «сервер онлайн гри».
* На сервері має бути поточна та максимальна кількість гравців.
* Програма випадковим чином має або відключати гравця від сервера, або підключати нового з черги.

#### Код модуля `queue_task.py`:

```python
import random
import time
from queue import Queue


class Server:
    def __init__(self):
        self.players = 0
        self.max_players = 5
        self.queue = Queue()

    def connect_player(self):
        if self.players >= self.max_players:
            print("Server is full!")
            return
        if not self.queue.is_empty():
            self.players += 1
            player_name = self.queue.dequeue()
            print(f"Player {player_name} connected")

    def disconnect_player(self):
        if self.players == 0:
            return
        print("Player disconnected")
        self.players -= 1
        self.connect_player()

    def add_player(self, player_name):
        self.queue.enqueue(player_name)
        self.connect_player()


if __name__ == "__main__":
    server = Server()

    while True:
        if random.randint(0, 1):
            server.disconnect_player()
        else:
            server.add_player(f"Player_{random.randint(1, 100)}")

        print(f"Server online: {server.players}")
        print("Server queue:")
        server.queue.display()
        time.sleep(1)
```

---

## 🧠 Запитання для самоперевірки

1. Що таке стек і який принцип його роботи?
2. Що таке черга і чим вона відрізняється від стеку?
3. У чому різниця між LIFO та FIFO?
4. Що таке `Node` у зв’язному списку і для чого він потрібен у стеку чи черзі?
5. Чому для реалізації черги важливо знати `front` і `rear`?
6. Навести приклад використання стеку в реальному житті.
7. Навести приклад використання черги в реальному житті.
