import random as rnd
import tkinter as tk
import time

root = tk.Tk()
root.title("Самый бесполезный сортировщик")

sorting_type = 1

list_to_sort = []
for x in range(60):
    list_to_sort.append(x+1)
    print(list_to_sort)
rnd.shuffle(list_to_sort)

root.resizable(False,False)
root.geometry(f"{80+15*len(list_to_sort)+(15*(len(list_to_sort)-1))}x{20*(max(list_to_sort)+1)+100}")
canvas = tk.Canvas(root, width=40+15*len(list_to_sort)+(15*(len(list_to_sort)-1)), height=20*(max(list_to_sort)+1)+20, bg="black")
canvas.pack()
button = tk.Button(root, width=18, height=3,text="Начать сортировку", command=lambda: choosing_sorting_type(sorting_type))
button.pack(pady=20)

def create_polls(list_of_nums):
    canvas.delete("all")
    step_off = 0
    for tab in (list_of_nums):
        canvas.create_rectangle(20+step_off, 20*min(list_of_nums), 20+step_off+15, 20*(tab+1), fill="lime")
        step_off += 30

create_polls(list_to_sort)

def sorted_check(list_of_nums):
    nums_in_correct = 0
    for x in range(len(list_of_nums)):
        try:
            if list_of_nums[x] <= list_of_nums[x+1]:
                nums_in_correct += 1
        except IndexError:
            pass
    return(nums_in_correct)

def choosing_sorting_type(type):
    if type = 1:
        bogo_sort(list_to_sort)
    elif type = 2:
        better_sort(list_to_sort)

def bogo_sort():
    rnd.shuffle(list_to_sort)
    while True:
        if sorted_check(list_to_sort) == (len(list_to_sort)-1):
            create_polls(list_to_sort)
            print(list_to_sort)
            break
        else:
            rnd.shuffle(list_to_sort)
            create_polls(list_to_sort)
            root.update()

def better_sort():
    rnd.shuffle(list_to_sort)
    while True:
        if sorted_check(list_to_sort) == (len(list_to_sort)-1):
            create_polls(list_to_sort)
            print(list_to_sort)
            break
        else:
            for x in range(len(list_to_sort)):
                    try:
                        if list_to_sort[x] >= list_to_sort[x+1]:
                            list_to_sort[x], list_to_sort[x+1] = list_to_sort[x+1], list_to_sort[x]
                        create_polls(list_to_sort)
                        root.update()
                        time.sleep(0.01)
                    except IndexError:
                        pass

root.mainloop()
