from datetime import datetime
import time
import smtplib
import os
import json
from email.message import EmailMessage

from dotenv import load_dotenv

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
        return {}

def save_tasks(tasks):
    with open(TASKS_FILE, 'w', encoding='utf-8') as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)

def send_email(task):
    message = EmailMessage()
    message['From'] = EMAIL_ADDRESS
    message['To'] = EMAIL_TO
    message['Subject'] = 'напоминание озадаче'

    message.send_content(
        f'время выполнить задачу\n'
        f'здача {task['title']}\n'
        f'время {task['time']}\n'
    )
    server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT)
    server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
    server.send_message(message)
    server.quit()
    print(' correct ')


