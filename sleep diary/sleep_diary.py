import statistics as stat
import datetime as dt

diary = {}

def show_menu():
    print("="*10, "SLEEP DIARY", "="*10)
    print("1. Добавить запись")
    print("2. Посмотреть историю")
    print("3. Общая статистика")
    print("4. Статистика за 7 дней")
    print("0. Выход")
    choice = input("\nВыберите действие: ")
    if choice.isdigit():
        if int(choice) > -1 and int(choice) <5:
            return int(choice)
        else:
            print("Это число не является выбором")
            return False
    else:
        print("Это не число")
        return False

print(show_menu())

def add_writing(date = "1.2.26", go_to_sleep_time = "23:00", wake_up_time = "00:00"):
    go_to_sleep_hours, go_to_sleep_minutes = int(go_to_sleep_time[:2]), int(go_to_sleep_time[3:5])
    wake_up_hours, wake_up_minutes = int(wake_up_time[:2]), int(wake_up_time[3:5])
    total_wake_up = wake_up_hours*60+wake_up_minutes
    total_to_sleep = go_to_sleep_hours*60+go_to_sleep_minutes
    total_time = 1440-abs(total_wake_up-total_to_sleep)
    diary[f"{date}"] = total_time
    print(total_time/60)

add_writing()
print(diary)