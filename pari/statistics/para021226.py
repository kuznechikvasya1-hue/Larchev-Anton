import statistics as stat

list_of_time = []

def time_stats(time_list):
    print(f"Среднее время в дороге: {stat.mean(time_list)//60} часов {stat.mean(time_list)%60} минут")
    print(f"Медианное время дороги: {stat.median(time_list)//60} часов {stat.median(time_list)%60} минут")

#for x in range(10):
#    list_of_time.append(int(input(f"Ваше время в {x+1} день: ")))

#time_stats(list_of_time)

sleeping_time = [8.5, 4.0, 9.0, 5.5, 8.0, 900.5, 7.5, 9.5, 4.5, 8.0]

def sleep_stats(sleeping):
    if stat.mean(sleeping) > 7:
        if stat.mean(sleeping) > 9:
            print("Вы спите... ДОФИГА 🤬🤬🤬")
        else:
            print("Вы спите хорошо 👍👍👍")
    else:
        print("Вы спите... ПЛОХО 😨😨😨")
    print(f"дисперсия сна: {stat.variance(sleeping)}")

#sleep_stats(sleeping_time)
