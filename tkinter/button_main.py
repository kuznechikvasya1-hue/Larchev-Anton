import tkinter as tk
import random
root = tk.Tk()
root.geometry("800x600")
root.title("кнопка цвет меняет ыхыхых")
root.resizable(False, False)

colored_lable = tk.Label(root, text="цвет менять надо", font=("Arial", 40))
colored_lable.pack(pady=200)

def change_color(label, window):
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    color = f"#{r:02x}{g:02x}{b:02x}"
    inv_color = f"#{255 - r:02x}{255 - g:02x}{255 - b:02x}"
    label.config(bg=color, fg=inv_color)
    window.configure(bg=color)
    #root.after(50, lambda: change_color(colored_lable, root))

def change_text(label):
    text_lab = ""
    for x in range(20):
        text_lab += random.choice(list("абвгдеёжзийклмнопрстуфхцчшщъыьэюя "))
    label.config(text=f"{random.randint(-100, 100)}")

button = tk.Button(root, width= 16, text="Поменять цвет", command=lambda: change_color(colored_lable, root))
button.pack()
second_button = tk.Button(root, width= 16, text="Поменять текст", command=lambda: change_text(colored_lable))
second_button.pack()
third_button = tk.Button(root, width= 16, text="убрать текст", command=lambda: colored_lable.config(text=""))
third_button.pack()

root.mainloop()