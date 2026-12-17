from datetime import datetime
import time
import smtplib
import os
import json
from email.message import EmailMessage

from dotenv import load_dotenv

load_dotenv()

EMAIL_ADDRESS = os.getenv('EMAIL_ADDRESS')
EMAIL_TO=os.getenv('EMAIL_TO')
TASKS_FILE = 'tasks.json'
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD')

SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 465

def load_tasks():
    ''' функция загрузки задачи из файла'''
    try:
        with open(TASKS_FILE, 'r', encoding='utf-8') as file:
            tasks = json.load(file)
        return tasks
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    ''' функция save задачи из файла'''
    with open(TASKS_FILE, 'w', encoding='utf-8') as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)

def send_email(task):
    ''' функция send message'''
    message = EmailMessage()
    message['From'] = EMAIL_ADDRESS
    message['To'] = EMAIL_TO
    message['Subject'] = 'напоминание о задаче'

    message.set_content(
        f'время выполнить задачу\n'
        f'здача {task['title']}\n'
        f'время {task['time']}\n'
    )
    server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT)
    server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
    server.send_message(message)
    server.quit()
    print(' correct ')

def add_tasks(tasks):
    print("Molodets")
    title = input("name zadach: ")
    date = input("date (GGGG-mm-dd): ")
    task_time = input("time (HH:MM): ")
    try:
        datetime.strptime(f"{date} {task_time}",
                          "%Y-%m-%d %H:%M")
    except ValueError:
        print("Vedite")
        return
    task = {
        "title": title,
        "time":f"{date} {task_time}",
        'completed': False
    }
    tasks.append(task)
    save_tasks(tasks)
    print('zadacha add ')

def show_tasks(tasks):
    print("spisok_zadach")
    if not tasks:
        print('not messeage')
        return
    for index,task in enumerate(tasks, start=1):
        state = '✅'if task['completed'] else '⏰'
        print(f'{index}. {task["title"]} {state}')

def delete_task(tasks):
    show_tasks(tasks)

    if not tasks:
        return

    try:

        number = int(
            input("Номер задачи для удаления: ")
        )

        if number < 1 or number > len(tasks):
            print("Такого номера нет.")
            return

        deleted_task = tasks.pop(number - 1)

        save_tasks(tasks)

        print(
            f"Удалена задача: "
            f"{deleted_task['title']}"
        )

    except ValueError:

        print("Нужно ввести число.")

def check_tasks(tasks):
    now = datetime.now()

    for task in tasks:

        if task["completed"]:
            continue

        task_time = datetime.strptime(
            task["time"],
            "%Y-%m-%d %H:%M"
        )

        if now >= task_time:

            print()
            print("НАПОМИНАНИЕ!")
            print(f"Задача: {task['title']}")

            try:

                send_email(task)

                task["completed"] = True

                save_tasks(tasks)

            except Exception as error:

                print("Не удалось отправить письмо.")
                print(f"Ошибка: {error}")

def run_calendar(tasks):
    print()
    print("📅 Календарь запущен!")
    print("Для остановки нажмите Ctrl + C")

    try:

        while True:
            check_tasks(tasks)

            now = datetime.now()

            print(
                f" Проверка: "
                f"{now.strftime('%d.%m.%Y %H:%M')}"
            )

            time.sleep(5)

    except KeyboardInterrupt:

        print()
        print("Календарь остановлен.")

def menu():
    tasks = load_tasks()

    while True:

        print()
        print("=" * 40)
        print("Календарь Елены и Влада")
        print("=" * 40)

        print("1. 📋 Показать задачи")
        print("2. ➕ Добавить задачу")
        print("3. 🗑 Удалить задачу")
        print("4. ▶️ Запустить календарь")
        print("5. ❌ Выход")

        choice = input(
            "Выберите действие: "
        )

        if choice == "1":

            show_tasks(tasks)

        elif choice == "2":

            add_tasks(tasks)

        elif choice == "3":

            delete_task(tasks)

        elif choice == "4":

            run_calendar(tasks)

        elif choice == "5":

            print("До свидания!")

            break

        else:

            print("Неверный пункт меню.")

if __name__ == "__main__":
    menu()

