import statistics as stat

list_of_time = []

def time_stats(time_list):
    print(f"Среднее время в дороге: {stat.mean(time_list)//60} часов {stat.mean(time_list)%60} минут")
    print(f"Медианное время дороги: {stat.median(time_list)//60} часов {stat.median(time_list)%60} минут")

for x in range(10):
    list_of_time.append(int(input(f"Ваше время в {x+1} день: ")))

time_stats(list_of_time)