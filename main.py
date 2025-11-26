users = {
    "матвій": "18-25",
    "оля": "26-35",
    "ваня": "36-45"
}

name = input("Введіть ім'я користувача")

try:
    age_group = users[name]
    print(f"Вікова група користувача {name} {age_group}")
except KeyError:
    print(f"Користувача з імям {name} не знайдено")