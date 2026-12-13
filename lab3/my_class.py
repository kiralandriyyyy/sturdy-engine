from pathlib import Path


class MyName:
    """Клас для представлення користувачів з іменем, унікальним id та електронною поштою."""
    total_names = 0  # Змінна класу — лічильник створених екземплярів
    greeting = "Hello to everyone!"  # Текст привітання за замовчуванням

    def __init__(self, name=None, domain="itcollege.lviv.ua") -> None:
        """Конструктор класу: ініціалізує атрибути об'єкта."""
        if name is None:
            # Виклик anonymous_user() створює проміжний об'єкт MyName("Anonymous")
            name = self.anonymous_user().name
        if not name.isalpha():
            raise ValueError("Ім'я повинно складатися лише з літер!")
        self.name = name[0].upper() + name[1:]  # Перша літера завжди велика
        self.domain = domain
        MyName.total_names += 1
        self.my_id = self.total_names

    @property
    def whoami(self) -> str:
        """Властивість для виводу імені користувача."""
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        """Властивість для отримання електронної адреси."""
        return self.create_email()

    @property
    def full_name(self) -> str:
        """Повертає форматований рядок з номером, іменем та поштою користувача."""
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def create_email(self, domain=None) -> str:
        """Формує email із можливістю вказати інший домен."""
        return f"{self.name}@{domain or self.domain}"

    def name_length(self) -> int:
        """Повертає кількість символів в імені."""
        return len(self.name)

    def save_to_file(self, filename="users.txt") -> None:
        """Дописує інформацію про користувача у текстовий файл."""
        with open(filename, "a", encoding="utf-8") as file:
            file.write(self.full_name + "
")

    @classmethod
    def anonymous_user(cls):
        """Метод класу для створення анонімного користувача."""
        return cls("Anonymous")

    @classmethod
    def set_greeting(cls, message: str) -> None:
        """Змінює стандартне привітання для всіх екземплярів класу."""
        cls.greeting = message

    @staticmethod
    def say_hello(message=None) -> str:
        """Статичний метод для виводу привітання."""
        return f"You say: {message if message is not None else MyName.greeting}"


if __name__ == "__main__":
    users_file = Path(__file__).with_name("users.txt")
    users_file.unlink(missing_ok=True)  # Очищаємо файл перед новим запуском

    print("Розпочинаємо створювати обєкти!")

    names = ("Bohdan", "Marta", None, "andrii")
    all_names = {name: MyName(name) for name in names}

    for name, me in all_names.items():
        print(f"""{">*<"*20}
This is object attribute: {me.name} / {me.my_id}
This is {type(MyName.whoami)}: {me.whoami} / {me.my_email}
This is full_name: {me.full_name}
Letters in name: {me.name_length()}
Email with other domain: {me.create_email("gmail.com")}
This is static {type(MyName.say_hello)} with defaults: {me.say_hello()}
This is class variable {type(MyName.total_names)}: from class {MyName.total_names} / from object {me.total_names}
{"<*>"*20}""")
        me.save_to_file(users_file)

    print(f"Імен у списку names: {len(names)}, створено об'єктів MyName: {MyName.total_names}")

    print("
Змінюємо привітання:")
    print(me.say_hello("Привіт усім!"))
    MyName.set_greeting("Слава Україні!")
    print(me.say_hello())

    print("
Домен для конкретного користувача:")
    student = MyName("olena", domain="student.itcollege.lviv.ua")
    print(student.full_name)

    print("
Перевірка валідації імені:")
    for bad_name in ("R2D2", "Ivan!", "Іван Петро"):
        try:
            MyName(bad_name)
        except ValueError as err:
            print(f"{bad_name!r}: ValueError: {err}")

    print(f"
Вміст файлу {users_file.name}:")
    print(users_file.read_text(encoding="utf-8"), end="")
