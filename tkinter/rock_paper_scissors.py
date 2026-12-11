import tkinter as tk
import random
root = tk.Tk()
root.geometry("800x800")
root.resizable(False, False)
root.title("Камень ножницы бумага")

list_of_picks = ["камень", "ножницы", "бумага"]
score = [0]

score_label = tk.Label(root, text=f"Счёт: {score[0]}", fg="#05a300", font=("Arial", 20))
button_leave = tk.Button(root, text="покинуть игру", width=14, height=2, font=("Arial", 12), command=root.destroy)
game_canvas = tk.Canvas(root, width=800, height=600, bg="#05a300")
game_canvas.pack(anchor="s")
score_label.pack(pady=35, padx=40, anchor="sw", side="left")
button_leave.pack(side="right", anchor="se", padx=50, pady=30)
round_label = tk.Label(game_canvas, text="Ничья! ты выбрал ножницы, и компьютер выбрал ножницы", bg="#05a300", fg="#ffffff", font=("Arial", 20))
button_rock = tk.Button(game_canvas, text="камень", width=10, height=2, font=("Arial", 18), command=lambda: game_backend(0))
button_scissors = tk.Button(game_canvas, text="ножницы", width=10, height=2, font=("Arial", 18), command=lambda: game_backend(1))
button_paper = tk.Button(game_canvas, text="бумага", width=10, height=2, font=("Arial", 18), command=lambda: game_backend(2))
game_canvas.create_window(400, 250, window=button_rock)
game_canvas.create_window(400, 350, window=button_scissors)
game_canvas.create_window(400, 450, window=button_paper)
game_canvas.create_window(400, 100, window=round_label)

def game_backend(player_choice):
    pc_choice = random.randint(0, 2)
    if player_choice < pc_choice:
        if player_choice == 0 and pc_choice == 2:
            round_label.config(text=f"Проигрыш! ты выбрал {list_of_picks[player_choice]}, и компьютер выбрал {list_of_picks[pc_choice]}")
            score[0] = score[0]-1
        else:
            round_label.config(text=f"Победа! ты выбрал {list_of_picks[player_choice]}, и компьютер выбрал {list_of_picks[pc_choice]}")
            score[0] = score[0]+1
    elif player_choice == 2 and pc_choice == 0:
        round_label.config(text=f"Победа! ты выбрал {list_of_picks[player_choice]}, и компьютер выбрал {list_of_picks[pc_choice]}")
        score[0] = score[0]+1
    elif player_choice > pc_choice:
        round_label.config(text=f"Проигрыш! ты выбрал {list_of_picks[player_choice]}, и компьютер выбрал {list_of_picks[pc_choice]}")
        score[0] = score[0]-1
    elif player_choice == pc_choice:
        round_label.config(text=f"Ничья! ты выбрал {list_of_picks[player_choice]}, и компьютер выбрал {list_of_picks[pc_choice]}")
    score_label.config(text=f"Счёт: {score[0]}")


root.mainloop()