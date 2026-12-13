QUESTIONS = [
    {
        "question": "Яка команда показує стан файлів у репозиторії?",
        "options": ["git status", "git push", "git clone"],
        "answer": 1,
    },
    {
        "question": "Яка команда готує файли до коміту?",
        "options": ["git pull", "git add", "git branch"],
        "answer": 2,
    },
    {
        "question": "Що зберігає коміт?",
        "options": [
            "Знімок підготовлених змін в історії",
            "Копію проєкту на робочий стіл",
            "Пароль від GitHub",
        ],
        "answer": 1,
    },
    {
        "question": "Яка команда завантажує віддалені зміни в наявний репозиторій?",
        "options": ["git init", "git pull", "git log"],
        "answer": 2,
    },
    {
        "question": "Для чого створюють нову гілку?",
        "options": [
            "Щоб безпечно працювати над окремою зміною",
            "Щоб видалити історію",
            "Щоб перейменувати файл",
        ],
        "answer": 1,
    },
]


def is_correct_answer(answer: str, correct_option: int) -> bool:
    """Return whether the entered option number is the correct one."""
    try:
        selected = int(answer)
    except ValueError:
        return False
    return selected == correct_option


def run_quiz() -> None:
    """Run the Git Quest quiz in a terminal."""
    score = 0
    print("🐙 Git Quest — перевір свої знання про Git!\n")

    for number, item in enumerate(QUESTIONS, start=1):
        print(f"{number}. {item['question']}")
        for option_number, option in enumerate(item["options"], start=1):
            print(f"   {option_number}) {option}")

        while True:
            answer = input("Твоя відповідь (номер): ").strip()
            if answer.isdigit() and 1 <= int(answer) <= len(item["options"]):
                break
            print(f"Введи число від 1 до {len(item['options'])}.")

        if is_correct_answer(answer, item["answer"]):
            score += 1
            print("Правильно! 🎉\n")
        else:
            correct = item["options"][item["answer"] - 1]
            print(f"Не зовсім. Правильна відповідь: {correct}\n")

    print(f"Результат: {score} з {len(QUESTIONS)}")
    if score == len(QUESTIONS):
        print("Ідеально! Ти Git-герой! 🌟")
    elif score >= len(QUESTIONS) // 2:
        print("Гарна робота! Ще трохи практики — і буде максимум. 💪")
    else:
        print("Час повторити команди та спробувати ще раз. 📘")
