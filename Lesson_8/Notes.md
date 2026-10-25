Lesson 8. Структури даних


👀 Мета
Навчитися працювати з heapq, OrderedDict, реалізовувати LRU кеш, розуміти ефективність алгоритмів для топ-k задач та кешування.
Поглибити розуміння різниці між простим сортуванням і структурою даних heap для великих потоків даних.

🔧 Технічне завдання 
Реалізувати heapq приклади (мін-купа, топ-k продукти, merge), LRU Cache через OrderedDict та імплементувати його як декоратор для ефективного обчислення Фібоначчі. 

🔍Повторення 
Мін-купа – бінарна купа, де найменший елемент завжди на вершині (heap[0]).
Макс-купа – бінарна купа, де найбільший елемент завжди на вершині.
heapify – функція, яка перетворює список у купу in-place, підтримуючи властивості купи.
heappush – вставка елемента у купу з підтримкою інваріанту.
heappop – видалення мінімального елемента з купи.
heappushpop – вставка нового елемента і одночасне повернення мінімального (ефективно).
heapreplace – видалення мінімального елемента та вставка нового (push після pop).
nlargest / nsmallest – отримання найбільших/найменших n елементів із колекції.
merge – злиття кількох відсортованих потоків у один відсортований потік без додаткових структур даних.
OrderedDict – словник, який зберігає порядок вставки елементів.
move_to_end – переміщує елемент у кінець або початок OrderedDict.
popitem – видаляє та повертає елемент (останній або перший залежно від параметра last).
get – отримання значення з кешу; при використанні LRU переміщує ключ у кінець.
put – додавання або оновлення елемента у кеші; видаляє найстаріший, якщо перевищено ємність.



🤖 Хід роботи

Створити новий проєкт або venv в Pycharm.

Створити відповідні теки та файли.
Lesson-8/
│
├── main.py
├── heaps_q.py
├── lru_cache.py
└── task.py 


Heaps в heapq
heapq реалізує бінарну мін-купу поверх звичайного списку Python.
Мін-купа гарантує, що найменший елемент завжди на позиції heap[0].
Реалізація економна — купа зберігається в звичайному списку, а heapq надає функції для підтримки.

heapq.heapify(list)
Перетворює список у купу за місцем (in-place).
Складність: O(n) (не O(n log n) — оптимальний алгоритм "sift-down" знизу вгору).

heapq.heappush(heap, item)
Додає item у купу (вставка, підтримка інваріанту).
Складність: O(log n).


heapq.heappop(heap)
Вилучає і повертає найменший елемент (heap[0]).
Складність: O(log n).
Якщо купа порожня — кидає IndexError.

heapq.heappushpop(heap, item)
Ефективно робить heappush потім heappop (оптимізовано).
Поведінка: додає item, потім повертає найменший елемент.
Оптимізація: якщо item не кращий за поточний мінімум, функція може просто повернути item без змін купи.
Складність: O(log n), але часто швидше, ніж окремо push + pop.

heapq.heapreplace(heap, item)
Вилучає найменший елемент, потім вставляє item.
Відмінність від heappushpop: тут відбувається pop перш, push потім — отже якщо item дуже малий, воно все одно буде вкинуте в купу.
Виклик має сенс, коли хочете відразу замінити найменший елемент новим (не чекати перевірок).
Складність: O(log n).

heapq.merge() дозволяє злити кілька відсортованих ітераторів у один відсортований потік без створення нових великих структур даних.

Приклади використання:
Планувальники / таск-менеджери (Priority queues).
Алгоритми графів (Dijkstra, A*).
Топ-k (лог-аналіз, аналітика).
Злиття великих відсортованих файлів/логів (heapq.merge).
Онлайн-алгоритми (медіана, стрімінг).

Приклад 1:
import heapq
tasks = [
   (2, "Send report"),
   (1, "Fix critical bug"),
   (4, "Email client"),
   (2, "Code review")
]
heapq.heapify(tasks)


heapq.heappush(tasks, (3, "Deploy to prod"))


while tasks:
   priority, task = heapq.heappop(tasks)
   print(f"Pr: {priority} || Task: {task}")

Приклад 2:
import heapq
logs1 = ["2025-08-28 A", "2025-08-30 C"]
logs2 = ["2025-08-29 B", "2025-08-31 D"]
for line in heapq.merge(logs1, logs2):
   print(line)

Завдання. Реалізувати метод знаходження k-кількості топ-товарів з txt файлу.

Приклад файлу sales.txt:
TV 500
Laptop 1200
Phone 900
Headphones 400
Tablet 750
Camera 600
Speaker 300
Smartwatch 950
Monitor 800
Printer 450
Router 350

Реалізація завдання:
def top_k_products(filename, k):
   heap = []
   with open(filename, 'r') as f:
       for line in f:
           name, count = line.strip().split()
           count = int(count)


           if len(heap) < k:
               heapq.heappush(heap, (count, name))
           else:
               heapq.heappushpop(heap, (count, name))


   return sorted(heap, key=lambda x: x[0], reverse=True)




if __name__ == "__main__":
   top_products = top_k_products('sales.txt', 3)
   for count, name in top_products:
       print(f"{name}: {count}")



Аналогом є готові функції nlargest та nsmallest в heapq.

Різниця між реалізаціями в heapq та простим сортуванням.
1. Вартість сортування
Якщо n = 10 млн елементів, то сортування займає:
O(n log n) операцій.
Для 10 млн → приблизно 240 млн операцій порівняння.
Якщо k = 10, то heap-підхід:
O(n log k) = 10 млн × log(10) ≈ 33 млн операцій.
Різниця у 7 разів швидше, якщо k дуже мале порівняно з n.

2. Пам’ять
При сортуванні ти тримаєш весь масив у пам’яті.
При heapq ти зберігаєш лише k елементів (наприклад, 10), тобто економія пам’яті у сотні тисяч разів.

3. Потокова обробка
Якщо дані приходять стрімом (наприклад, з файлу або API), ти не можеш спочатку зібрати все для сортування.
heapq дозволяє обробляти елементи на льоту, не чекаючи кінця потоку.

4. Коли сортування ок?
n невелике (до кількох тисяч).
Дані вже у пам’яті.
Тобі потрібні всі відсортовані елементи, а не лише топ-k.
Тоді sorted(data)[-k:] цілком нормальний варіант.

Практична перевірка витраченого часу.
import heapq
import random
import time


n = 10_000_000
k = 10
data = [random.randint(1, 1_000_000) for _ in range(n)]


start = time.time()
top_sorted = sorted(data)[-k:]
end = time.time()
print("Sort:", end - start)


start = time.time()
top_heap = heapq.nlargest(k, data)
end = time.time()
print("heapq:", end - start)


OrderedDict
OrderedDict з модуля collections — це словник, який зберігає порядок вставки елементів.

У звичайному словнику Python 3.7+ порядок вставки теж зберігається, але OrderedDict має додаткові методи для роботи з порядком, що робить його корисним у задачах кешування, LRU та алгоритмах.

Створення
from collections import OrderedDict


od = OrderedDict()
od['a'] = 1
od['b'] = 3
od['c'] = 2


print(od)  # OrderedDict([('a', 1), ('b', 2), ('c', 3)])


move_to_end(key, last=True)
Переміщує елемент в кінець (last=True) або на початок (last=False).

od.move_to_end('b')
print(od)  # OrderedDict([('a', 1), ('c', 3), ('b', 2)])


od.move_to_end('c', last=False)
print(od)  # OrderedDict([('c', 3), ('a', 1), ('b', 2)])

popitem(last=True)
Видаляє і повертає елемент:
last=True → останній
last=False → перший

item = od.popitem(last=False)
print(item)  # ('c', 3)
print(od)    # OrderedDict([('a', 1), ('b', 2)])

Приклад використання
from collections import OrderedDict


class LRUCache:
   def __init__(self, capacity):
       self.cache = OrderedDict()
       self.capacity = capacity


   def get(self, key):
       if key in self.cache:
           self.cache.move_to_end(key)
           return self.cache[key]
       return -1


   def put(self, key, value):
       if key in self.cache:
           self.cache.move_to_end(key)
       elif len(self.cache) >= self.capacity:
           self.cache.popitem(last=False)
       self.cache[key] = value






cache = LRUCache(3)
cache.put(1, "A")
cache.put(2, "B")
cache.put(3, "C")
print(cache.cache)  # OrderedDict([(1, 'A'), (2, 'B'), (3, 'C')])


cache.get(2)        
cache.put(4, "D")   
print(cache.cache)  # OrderedDict([(3, 'C'), (2, 'B'), (4, 'D')])

Завдання. У файлі lru_cache.py створити LRU Cache декоратор, застосувати його у методі обчислення послідовності фібоначчі та вивести до консолі роботу кешування.

from collections import OrderedDict
from functools import wraps


def lru_cache_decorator(capacity=5):
   cache = OrderedDict()


   def decorator(func):
       @wraps(func)
       def wrapper(*args, **kwargs):
           key = (args, tuple(sorted(kwargs.items())))


           if key in cache:
               cache.move_to_end(key)
               result = cache[key]
               print(f"[CACHE HIT] Key: {key}, Cache: {list(cache.keys())}")
               return result


           result = func(*args, **kwargs)
           cache[key] = result


           if len(cache) > capacity:
               removed = cache.popitem(last=False)
               print(f"[CACHE EVICT] Removed: {removed}")


           print(f"[CACHE ADD] Key: {key}, Cache: {list(cache.keys())}")
           return result
       return wrapper
   return decorator




@lru_cache_decorator(capacity=3)
def fib(n):
   if n < 2:
       return n
   return fib(n-1) + fib(n-2)


print(fib(5))
print(fib(4))
print(fib(3))
print(fib(5))

👨‍💻ГОТОВИЙ ПОВНИЙ КОД

🧠 Запитання
Що таке мін-купа і чим вона відрізняється від звичайного списку?
Яка складність операцій heappush та heappop?
У яких ситуаціях вигідніше використовувати heap для top-k замість сортування?
Що таке OrderedDict і як його метод move_to_end використовується в LRU?
Чим відрізняються heappushpop та heapreplace?
Як працює LRU Cache декоратор, і чому він економить ресурси при рекурсивних викликах Фібоначчі?
Як heapq.merge допомагає об’єднувати великі потоки даних без додаткової пам’яті?


