import tkinter as tk

root = tk.Tk()
root.configure(background="black")
root.geometry("1000x800")

label = tk.Label(root, text="Коммунистическая партия китая хочет вас в китае")
label.pack()
label.config(background="#ffffff", foreground="#ff0000", font=('Comic Sans MS', 27, 'bold'), padx=23, pady=32)

def windower():
    new_root = tk.Toplevel()
    new_root.geometry("2560x1440")
    new_root.configure(background="#ff0000")
    new_canvas=tk.Label(new_root, text="Bing Jiling 👍 👍 👍", background="#ff0000", font=('Times New Roman', 20, 'bold'), foreground="#ffd000")
    new_canvas.pack()
    pasport_label = tk.Label(new_root, text="Ваш паспорт", background="#3700fd", foreground="#000000", padx=22, pady=28, font=('Times New Roman', 20, 'bold'))
    pasport_label.pack(pady=28)
    name_label=tk.Label(new_root, text="Ларчев Антон", background="#ffd000", font=('Aerial', 20, 'bold'), foreground="#ff0000", padx=92, pady=82)
    name_label.pack(pady=60)

button = tk.Button(text="Получить паспорт", command=windower)
button.pack(padx=35,pady=54)

root.mainloop()