from tkinter import *
from tkinter import messagebox
import json
def show_comics(parent,role="admin"):
    comics = Toplevel(parent)
    comics.iconbitmap("icon.ico")
    comics.state("zoomed")
    comics.resizable(False,False)
    comics.title("Comics")
    def go_back():
        comics.destroy()
        parent.deiconify()

    title = Label(comics, text= "ALEX'S PAGE",font=("Comic Sans MS",40,"bold"),fg="orange")
    title.pack(pady=35)

    back = Button(comics,text="Back",font=("Comics Sans MS",16,"bold"),fg="orange",bg="white",command= go_back)
    back.place(x=30,y=30)

    with open("comics.json", "r") as file:
        data = json.load(file)
    comic_names = data["comics"]

    def open_comic(comic):
        messagebox.showinfo("Comic",comic["title"])
    for comic in comic_names:

        btn = Button(comics,text= comic["title"],font=("Comic Sans MS",18,"bold"),bg="white",fg="orange",width=35,height=2,command=lambda comic = comic: open_comic(comic))
        btn.pack(pady=8)
