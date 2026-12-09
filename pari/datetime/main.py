import datetime as dt

datetime = dt.datetime.now()
#print(f"Полное время и дата: {datetime}")
date = dt.datetime
#print(f"Актуальная дата: {date}")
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

#print(f"сегодня {date.day} {months[str(date.month)]}")

def date_and_time():
    #print(datetime.strftime("сегодня %m.%d.%y"))
    print(f"сейчас {dt.datetime(datetime.year, datetime.month, datetime.day, datetime.hour, datetime.minute, datetime.second)}")

date_and_time()

birthday = dt.date(int(input("Год вашего рождения: ")), int(input("Месяц вашего рождения: ")), int(input("число вашего рождения: ")))
print(f"Я родился {birthday.year} года {birthday.month} месяца {birthday.day} дня")