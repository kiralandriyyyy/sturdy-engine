# Інтерактивна гра "Вгадай число": вибір дії користувачем та підрахунок статистики
import random
import sys

# Передача seed першим аргументом робить результат відтворюваним: python guess_game.py 42
if len(sys.argv) > 1:
    random.seed(int(sys.argv[1]))

target_number = random.choice(range(10, 101, 10))
current_value = 50
player_name = input("Введіть ваше ім'я: ")
print(f"Вітаю, {player_name}! Спробуй вгадати загадане число від 10 до 100. Стартове значення: {current_value}")

commands = {
    "w": "Додати 10 до числа",
    "s": "Відняти 10 від числа",
    "0": "Завершити гру",
}
stats = {cmd: 0 for cmd in commands}

print("Доступні команди:")
for cmd, desc in commands.items():
    print(f"| {cmd} - {desc}")

while True:
    choice = input(f"{player_name}, введи команду: ")
    if choice not in commands:
        print("Некоректна команда, спробуй ще раз")
        continue
    stats[choice] += 1

    if choice == "0":
        print("Гру завершено користувачем.")
        break
    if choice == "w":
        current_value += 10
    else:
        current_value -= 10
    print(f"Поточне число: {current_value}")

    if current_value > target_number:
        print("Твоє число більше за загадане.")
    elif current_value < target_number:
        print("Твоє число менше за загадане.")
    else:
        print(f"Супер, {player_name}! Ти вгадав число {target_number}!")
        break

print("Статистика ходів:")
for cmd, count in stats.items():
    print(f"  '{cmd}' ({commands[cmd]}) — {count} раз(и)")
