# Звіт до лабораторної роботи №3

![Логотип](https://github.com/BobasB/it_college/raw/main/reports/pictures/logo-lit.jpg)

## Тема: Знайомство з ООП. Написання програм з використанням ООП

### Мета роботи
Навчитись використовувати основні принципи ООП, розглянути конструкції побудови класу та створення об'єктів та навчитись працювати з ними.

---

### Файли роботи
| Файл | Опис |
|---|---|
| [`first_class.py`](./first_class.py) | базовий шаблон класу `MyName` із методичних матеріалів |
| [`my_class.py`](./my_class.py) | модифікований клас `MyName` з власним ім'ям та виконаними індивідуальними завданнями |
| [`users.txt`](./users.txt) | текстовий файл зі списком користувачів, створений методом `save_to_file()` |
| [`lectures.ipynb`](./lectures.ipynb) | приклади з лекцій та власний клас `LibraryBook` |

---

### Виконання роботи

#### Завдання 1. Матеріали з лекцій та власний приклад
У ноутбуці [`lectures.ipynb`](./lectures.ipynb) виконано та протестовано основні концепції ООП:
- створення порожнього класу `PassEmpty` та перевірка типів через `type()` і `__class__`;
- конструктор `__init__` зі статичними та параметризованими атрибутами (`MyClassWithAttributes`);
- взаємодія об'єктів через `self` і `other` у методі `compare_age`;
- властивості `@property` (`Student.get_info`), захищені від перезапису;
- модифікатори доступу (`public`, `_protected`, `__private`) у класі `StudentWithPrivateAttributes`;
- гра «Кубики» з класом `PlayerCube` (методи та властивості `score`, `wins`).

Результат гри з фіксованим `random.seed(42)`:

```text
Перевіряємо що гравці не махлюють: Андрій кидок кубика = 0, Олена кидок кубика = 0

Раунд 1:
Андрій кидок кубика = 6, Олена кидок кубика = 1
Виграв гравець: Андрій
...
Раунд 5:
Андрій кидок кубика = 6, Олена кидок кубика = 1
Виграв гравець: Андрій

Підсумки гри:
Андрій переміг 3 разів.
Олена переміг 1 разів.
```

Власний приклад — клас `LibraryBook` для обліку книг у бібліотеці коледжу з інкапсульованим полем читача `__borrower`, змінною класу `total_books` та властивістю `is_available`:

```text
Книгу 'Clean Code' видано читачу: Андрій
Помилка: книга 'Clean Code' вже на руках у Андрій
Книгу 'Clean Code' повернуто до бібліотеки
Статус: Clean Code (Robert Martin) — доступна | Усього книг у фонді: 2
```

#### Завдання 2. Базова програма на ООП (`first_class.py`)
Запущено початковий скрипт [`first_class.py`](./first_class.py) та проаналізовано роботу елементів класу `MyName`:
- `total_names = 0` — **змінна класу**, спільна для всіх екземплярів (використовується як лічильник);
- `__init__` — **конструктор**, ініціалізує атрибути об'єкта `self.name` і `self.my_id`;
- `whoami`, `my_email` — **властивості** (`@property`), викликаються як атрибути без круглих дужок;
- `create_email` — **метод екземпляра** (`self`);
- `anonymous_user` — **метод класу** (`@classmethod`, параметр `cls`);
- `say_hello` — **статичний метод** (`@staticmethod`).

#### Завдання 3. Модифікація класу `MyName` (`my_class.py`)
У файл [`my_class.py`](./my_class.py) додано власне ім'я з маленької літери (`"andrii"`), щоб перевірити автоматичне перетворення першої літери у велику, а також реалізовано всі додаткові вимоги:

```python
names = ("Bohdan", "Marta", None, "andrii")
```

##### Відповіді на контрольні питання та опис реалізації
1. **Чому при передачі `None` створюється об'єкт з іменем `Anonymous`?**  
   Якщо `name is None`, викликається метод класу `self.anonymous_user()`, який створює проміжний об'єкт `cls("Anonymous")`, з якого зчитується значення `.name`.
2. **Як змінити текст привітання `say_hello()`?**  
   Можна передати власний рядок аргументом `me.say_hello("Привіт усім!")` або змінити змінну класу `greeting` для всіх об'єктів одразу через метод класу `MyName.set_greeting("Слава Україні!")`.
3. **Підрахунок кількості літер імені (`name_length`)** — повертає `len(self.name)`.
4. **Чому кількість імен у кортежі не збігається з лічильником `total_names`?**  
   У кортежі `names` 4 елементи, але `total_names` дорівнює `5`, оскільки для `None` метод `anonymous_user()` створює додатковий тимчасовий об'єкт (який займає `id = 3`), а основний анонімний об'єкт отримує `id = 4`.
5. **Ім'я завжди з великої літери** — реалізовано через `name[0].upper() + name[1:]` (на відміну від `.capitalize()`, це не змінює регістр інших літер у подвійних іменах).
6. **Змінюваний домен пошти** — `create_email(self, domain=None)` дозволяє передати інший домен при виклику або використати значення `self.domain` за замовчуванням (`itcollege.lviv.ua`).
7. **Валідація імені** — перевірка `if not name.isalpha(): raise ValueError(...)` блокує цифри, пробіли та спецсимволи.
8. **Властивість `full_name`** — формує рядок вигляду `User #<id>: <name> (<email>)`.
9. **Збереження у файл (`save_to_file`)** — дописує рядки у файл [`users.txt`](./users.txt) у режимі `"a"`.

##### Результат виконання `python my_class.py`

```text
Розпочинаємо створювати обєкти!
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object attribute: Bohdan / 1
This is <class 'property'>: My name is Bohdan / Bohdan@itcollege.lviv.ua
This is full_name: User #1: Bohdan (Bohdan@itcollege.lviv.ua)
Letters in name: 6
Email with other domain: Bohdan@gmail.com
This is static <class 'function'> with defaults: You say: Hello to everyone!
This is class variable <class 'int'>: from class 5 / from object 5
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object attribute: Marta / 2
This is <class 'property'>: My name is Marta / Marta@itcollege.lviv.ua
This is full_name: User #2: Marta (Marta@itcollege.lviv.ua)
Letters in name: 5
Email with other domain: Marta@gmail.com
This is static <class 'function'> with defaults: You say: Hello to everyone!
This is class variable <class 'int'>: from class 5 / from object 5
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object attribute: Anonymous / 4
This is <class 'property'>: My name is Anonymous / Anonymous@itcollege.lviv.ua
This is full_name: User #4: Anonymous (Anonymous@itcollege.lviv.ua)
Letters in name: 9
Email with other domain: Anonymous@gmail.com
This is static <class 'function'> with defaults: You say: Hello to everyone!
This is class variable <class 'int'>: from class 5 / from object 5
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object attribute: Andrii / 5
This is <class 'property'>: My name is Andrii / Andrii@itcollege.lviv.ua
This is full_name: User #5: Andrii (Andrii@itcollege.lviv.ua)
Letters in name: 6
Email with other domain: Andrii@gmail.com
This is static <class 'function'> with defaults: You say: Hello to everyone!
This is class variable <class 'int'>: from class 5 / from object 5
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
Імен у списку names: 4, створено об'єктів MyName: 5

Змінюємо привітання:
You say: Привіт усім!
You say: Слава Україні!

Домен для конкретного користувача:
User #6: Olena (Olena@student.itcollege.lviv.ua)

Перевірка валідації імені:
'R2D2': ValueError: Ім'я повинно складатися лише з літер!
'Ivan!': ValueError: Ім'я повинно складатися лише з літери!
'Іван Петро': ValueError: Ім'я повинно складатися лише з літер!

Вміст файлу users.txt:
User #1: Bohdan (Bohdan@itcollege.lviv.ua)
User #2: Marta (Marta@itcollege.lviv.ua)
User #4: Anonymous (Anonymous@itcollege.lviv.ua)
User #5: Andrii (Andrii@itcollege.lviv.ua)
```

---

### Висновок
Під час виконання лабораторної роботи було засвоєно основи об'єктно-орієнтованого програмування в Python: створення класів і конструкторів, роботу зі змінними класу та атрибутами екземпляра, використання декораторів `@property`, `@classmethod`, `@staticmethod`, інкапсуляцію даних та валідацію вхідних значень. Мета роботи досягнута.

### Виконав
- **Студент:** Кіраль Андрій
- **Група:** КН-230
