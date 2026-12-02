import datetime as dt

datetime = dt.datetime.now()
print(f"Полное время и дата: {datetime}")
date = dt.datetime.today()
print(f"Актуальная дата: {date}")
months = {
    "1": "Января",
    "2": "Февраля",
    "3": "Марта",
    "4": "Апреля",
    "5": "Мая",
    "6": "Июня",
    "7": "Июля",
    "8": "Августа",
    "9": "Сентября",
    "10": "Октября",
    "11": "Ноября",
    "12": "Декабря"
}

print(f"сегодня {date.day} {months[str(date.month)]}")

def date_and_time():
    print(datetime.strftime("%m_%d_%y"))
    print(datetime.strftime("%H::%M::%S"))

date_and_time()