**Lesson 10\. Зв’язні списки.** ![Горизонтальная линия][image1]

# 👀 Мета

Познайомитись з структурою даних “Зв’язні списки”. Розібрати будову, з’єднання нод та практичне застосування однозв’язного списку. 

# 🔧 Технічне завдання 

Використовуючи ООП створити клас однозв’язного списку. Використати всі створені методи класу.

# 🔍Повторення 

1. **Зв’язний список** — структура даних, що складається з вузлів, кожен з яких зберігає значення і посилання на наступний вузол.  
2. **Node (вузол)** — елемент списку, що містить дані (value) і посилання (next) на наступний елемент.  
3. **Head (голова)** — перший елемент списку.  
4. **Tail (хвіст)** — останній елемент списку, у якого next \= None.  
5. Довжина списку — кількість елементів, зберігається в полі \_size або обчислюється під час проходження.  
6. **iter** — робить список ітерабельним, дозволяє перетворювати його в list() або використовувати у циклах for.  
7. **len** — повертає кількість елементів через len(ll).  
8. **repr** — рядкове представлення об’єкта, зручне для відлагодження.  
9. **Перевага** — швидке додавання/видалення на початку та в середині (немає потреби зсувати всі елементи як у list).  
10. **Недолік** — повільний доступ за індексом (потрібно йти від голови крок за кроком).

# 🤖 Хід роботи

1. ### Створити новий проєкт або venv в Pycharm.

2. ### Створити відповідні теки та файли.

| Lesson-10/ │ └── main.py |
| :---- |

   ### 

3. ### У файлі [main.py](http://main.py) підключимо потрібні модулі і почнемо створювати одноз’вязний список

`from dataclasses import dataclass`  
`from typing import Optional, Iterator`

`@dataclass`  
`class Node:`  
   `value: any`  
   `next: any = None`

Використовуючи dataclass створимо Node – елемент списку. Кожен елемент однозв’язного списку мусить мати значення (за бажанням розробника) та посилання на наступний елемент в списку.

4. ### Створення головного класу списку

`class LinkedList:`  
   `def __init__(self, iterable = None):`  
       `self.head: Optional[Node] = None`  
       `self.tail: Optional[Node] = None`  
       `self._size = 0`  
       `if iterable is Iterable:`  
           `for x in iterable:`  
               `self.append(x)`  
       `else:`  
           `self.append(iterable)`

Будь-який зв’язний список мусить мати посилання на голову (початок) та хвіст (кінець).  
Також потрібно зберігати розмір списку для реалізації наступних методів.  
Для зручності користування списком, дозволимо створювати його як зі звичайних списків, так і з одного єдиного значення.

5. ### Створення ітератору

   

`def __iter__(self) -> Iterator:`  
   `cur = self.head`  
   `while cur:`  
       `yield cur.value`  
       `cur = cur.next`

Ітератор – це метод, який “пояснює” як перебирати елементи списку, використовуючи вбудовані цикли.  
В цьому випадку, ітератор реалізований використовуючи метод-генератор.

6. ### Створення dunder методів repr та len

   

`def __repr__(self) -> str:`  
   `return "LinkedList([" + ", ".join(repr(x) for x in self) + "])"`

`def __len__(self) -> int:`  
   `return self._size`

Згадайте як, коли та для чого використовуються виществорені методи.

7. ### Отримання елементу

`def __getitem__(self, index: int) -> any:`  
   `if index < 0:`  
       `index += self._size`  
   `if index < 0 or index >= self._size:`  
       `raise IndexError("LinkedList index out of range")`  
   `cur = self.head`  
   `for _ in range(index):`  
       `assert cur is not None`  
       `cur = cur.next`  
   `assert cur is not None`  
   `return cur.value`

Для того, щоб ми могли отримати елемент за індексом, використовуючи list\[n\] замість створення окремого методу, наприклад list.get\_item(n) доцільно використати dunder метод getitem, та пояснити в ньому, що потрібно робити при використанні квадратних дужок.

8. ### Корисний dunder метод contains

   

`def __contains__(self, value: any) -> bool:`  
   `return self.find_node(value) is not None`

Dunder метод contains дозволяє використовувати структуру in, напр. if 5 **in** list.

9. ### Основні методи списку. Метод append.

`def append(self, value: any) -> None:`  
   `node = Node(value)`  
   `if not self.head:`  
       `self.head = self.tail = node`  
   `else:`  
       `assert self.tail is not None`  
       `self.tail.next = node`  
       `self.tail = node`  
   `self._size += 1`

Метод вставки нового елементу в кінець списку. Зверніть увагу, як призначаються вказівники на останній елемент.

10. ### Метод prepend.

    

`def prepend(self, value: any) -> None:`  
   `node = Node(value, next=self.head)`  
   `self.head = node`  
   `if self.tail is None:`  
       `self.tail = node`  
   `self._size += 1`  
Метод prepend обернений до append. Вставляє елемент в початок списку.

11. ### Метод insert.

`def insert_at(self, index: int, value: any) -> None:`  
   `if index <= 0:`  
       `self.prepend(value)`  
       `return`  
   `if index >= self._size:`  
       `self.append(value)`  
       `return`  
   `prev = self.head`  
   `for _ in range(index - 1):`  
       `assert prev is not None`  
       `prev = prev.next`  
   `node = Node(value, next=prev.next)`  
   `prev.next = node`  
   `self._size += 1`

Метод insert вставляє елемент в конкретне місце. Також зверніть увагу, як перезаписуються вказівники між елементами.

12. ### Метод remove.

    

`def remove(self, value: any) -> bool:`  
   `prev = None`  
   `cur = self.head`  
   `while cur:`  
       `if cur.value == value:`  
           `if prev:`  
               `prev.next = cur.next`  
           `else:`  
               `self.head = cur.next`  
           `if cur.next is None:`  
               `self.tail = prev`  
           `self._size -= 1`  
           `return True`  
       `prev, cur = cur, cur.next`  
   `return False`

Для видалення елементів по їх значенню.

13. ### Метод find.

    

`def find_node(self, value: any) -> Optional[Node]:`  
   `cur = self.head`  
   `while cur:`  
       `if cur.value == value:`  
           `return cur`  
       `cur = cur.next`  
   `return None`

Останнім реалізуємо метод пошуку ноди для того, щоб працював dunder метод contains.

14. ### Додаткові методи.

Окрім загальних та корисних методів, без яких важко створити справний зв’язний список, існують ще декілька, які варті уваги:

* To list – перетворює клас в звичайний python список  
* Pop front\\back – видалення першого\\останнього елементу  
* Reverse – обернення порядку елементів в списку  
* Sort – сортування елементів використовуючи Merge Sort.

15. ###  Часові складності.

    

Як будь-яка структура даних, зв’язні списки мають свої часові складності.

| Операція | Часова складність | Пояснення |
| ----- | ----- | ----- |
| append(value) | O(1) | Додає новий вузол у кінець через tail. |
| prepend(value) | O(1) | Додає новий вузол на початок через head. |
| insert\_at(index, value) | O(n) | Потрібно пройти список до index-1, щоб вставити вузол. |
| remove(value) | O(n) | Шукає вузол з потрібним значенням і видаляє його. |
| find\_node(value) | O(n) | Шукає вузол за значенням. |
| \_\_getitem\_\_(index) | O(n) | Доступ по індексу, доводиться пройти список від голови. |
| \_\_contains\_\_(value) | O(n) | Перевірка на наявність елемента (value in ll). |
| \_\_iter\_\_ | O(n) | Проходить усі вузли для ітерації або при list(ll). |
| \_\_len\_\_ | O(1) | \_size зберігає довжину списку, доступ миттєвий. |
| \_\_repr\_\_ | O(n) | Створює рядок із всіх елементів списку. |

16. ###  Завдання.

Використати всі створені методи в списку.

`# створюємо список з масиву`  
`ll = LinkedList([1, 2, 3])`  
`print(ll)  # LinkedList([1, 2, 3])`

`# append – додаємо в кінець`  
`ll.append(4)`  
`print(ll)  # LinkedList([1, 2, 3, 4])`

`# prepend – додаємо на початок`  
`ll.prepend(0)`  
`print(ll)  # LinkedList([0, 1, 2, 3, 4])`

`# insert_at – вставка за індексом`  
`ll.insert_at(2, 99)`  
`print(ll)  # LinkedList([0, 1, 99, 2, 3, 4])`

`# remove – видалення за значенням`  
`ll.remove(99)`  
`print(ll)  # LinkedList([0, 1, 2, 3, 4])`

`# find_node – знайти вузол`  
`node = ll.find_node(3)`  
`print(node)  # Node(value=3, next=Node(...))`

`# __contains__ – оператор in`  
`print(3 in ll)   # True`  
`print(10 in ll)  # False`

`# __getitem__ – доступ по індексу`  
`print(ll[0])   # 0`  
`print(ll[2])   # 2`  
`print(ll[-1])  # 4 (підтримує від’ємні індекси)`

`# __len__ – довжина`  
`print(len(ll))  # 5`

`# __iter__ – перетворення в list`  
`print(list(ll))  # [0, 1, 2, 3, 4]`

`# працює і в циклі`  
`for value in ll:`  
   `print(value, end=" ")  # 0 1 2 3 4`

17. ### Завдання\*.

Реалізувати історію браузера, використовуючи створений зв’язний список.

`# створюємо історію браузера`  
`history = LinkedList()`

`# користувач переходить на сайти`  
`for site in ["google.com", "youtube.com", "wikipedia.org", "github.com", "robocode.ua", "chat.openai.com"]:`  
   `history.append(site)`  
   `if len(history) > 5:   # обмежуємо максимум 5`  
       `history.remove(history[0])`

`print("Історія браузера:", list(history))`  
`# ['youtube.com', 'wikipedia.org', 'github.com', 'robocode.ua', 'chat.openai.com']`

`# дивимось останній сайт`  
`print("Останній сайт:", history[-1])  # chat.openai.com`

`# перевіряємо чи був користувач на сайті`  
`print("Був на github.com?", "github.com" in history)  # True`  
`print("Був на facebook.com?", "facebook.com" in history)  # False`

`# видаляємо сайт вручну`  
`history.remove("github.com")`  
`print("Після видалення:", list(history))`  
`# ['youtube.com', 'wikipedia.org', 'robocode.ua', 'chat.openai.com']`

# 👨‍💻[ГОТОВИЙ ПОВНИЙ КОД](https://github.com/pymaster-robocode/python-middle-lesson-10)

# 🧠 Запитання

1. Що таке зв’язний список і чим він відрізняється від масиву (list) у Python?  
2. Що таке вузол (Node) і які поля він містить?  
3. Що таке head і tail у зв’язному списку?  
4. Яка перевага зв’язного списку перед масивом при додаванні/видаленні елементів?  
5. Який недолік зв’язного списку при доступі за індексом?  
   

[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAloAAAAFCAYAAACdHELhAAAANUlEQVR4Xu3WoQEAMAzDsN6W/39a+XDDBER8gSfJAwDg3vwBAIAbRgsAoMRoAQCUGC0AgJIF4HHPdwtrR3QAAAAASUVORK5CYII=>
