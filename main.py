from datetime import datetime

task = 'to sing'
task_time = datetime(2026, 11, 26,20,2)
now = datetime.now()
print('#_#_' * 5)
print('    моя задача')
print('#_#_' * 5)
print(f'{now} сейчас ')

if now >= task_time:
    print(task)
else:
    print('私はこるですか')
