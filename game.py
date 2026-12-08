from tkinter import *
import random

def show_game(parent):
    game = Toplevel(parent)
    game.iconbitmap("icon.ico")
    game.geometry("500x400")
    game.resizable(False,False)
    game.title("Game")
    moves = ["камень","ножницы","бумага"]

    wins = {
        "камень":"ножницы",
        "ножницы":"бумага",
        "бумага":"камень"
        }


    title = Label(game,text="",font=("Comic Sans MS",22,"bold"),fg="purple")
    title.pack(pady=20)
    result = Label(game,text="",font=("Comic Sans MS",16))
    result.pack(pady=20)

    def play(player):
        bot = random.choice(moves)
        if player == bot:
            answer = "Ничья!"
        elif wins[player] == bot:
            answer ="Ты победил!"
        else:
            answer = "Компьютер победил!"
        result.config(text=(f"You: {player}\nComputer: {bot}\n\n{answer}"))

    for move in moves:
        button = Button(game,text=move,font=("Comic Sans MS",15,"bold"),fg="purple",bg="white",width=18,command=lambda move=move: play(move))
        button.pack(pady=5)


