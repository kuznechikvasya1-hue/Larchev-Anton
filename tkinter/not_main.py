import tkinter as tk
import datetime as dt
root = tk.Tk()

root.title("geometry dash")
root.geometry("400x400")

def not_a_virus():
    virus = tk.Toplevel()
    datetime = dt.datetime.now()
    virus.geometry("600x300")
    virus.configure(bg="black")
    virus_label = tk.Label(virus, text=f"ВАС ЗАХВАТИЛ ВИРУС АХ АХ АХ АХ {dt.datetime(datetime.year, datetime.month, datetime.day, datetime.hour, datetime.minute, datetime.second)}", fg="lime", bg="black", font=66)
    virus_label.pack()
    virus.after(30, not_a_virus)

label = tk.Label(root, width=10, height=20, bg="blue")
label.pack(side="right", padx= 25)
button = tk.Button(root, text="пупупу", width=6, height=3, command=not_a_virus)
button.pack(side="left", anchor="e", padx=25)

root.mainloop()