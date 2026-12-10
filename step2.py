from datetime import datetime
import time

tasks = [
    {
        "title":"to sing",
        'time': datetime(2026,12,3,19, 22),
        'completed': False
     },
    {
        "title":"вода water",
        'time': datetime(2026,12,3,19, 45),
        'completed': False
     },
    {
        "title":"спать",
        'time': datetime(2026,12,3,19, 59),
        'completed': False
     }
]

while True:
    now = datetime.now()

    for task in tasks:
        if not task['completed'] and now >= task['time']:
            print()
            print('dring')
            print(f'zadacha: {task["title"]}')
            print(f'time: {task["time"]}')

            task['completed'] = True

    time.sleep(10)



