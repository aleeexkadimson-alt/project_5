from tkinter import *
from films import show_films
from series import show_series
from books import show_books
from comics import show_comics
from game import show_game
from tkinter import messagebox
def show_main_menu(parent, role="admin"):
    menu = Toplevel(parent)
    menu.iconbitmap("icon.ico")
    menu.state("zoomed")
    menu.resizable(False,False)
    menu.title("Alex's Page")

    def open_category(category):
        if role == "guest":
            messagebox.showwarning("Access denied","You are only a Guest!Please become an Administrator or Special Guest")
        else:
            menu.withdraw()
            category(menu,role)


    def go_back():
        menu.destroy()
        parent.deiconify()

    title= Label(menu,text="ALEX'S PAGE",font=("Comic Sans MS",40,"bold"),bg="orange")
    title.pack(pady=35)

    back = Button(menu,text="Back",font=("Comics Sans MS",16,"bold"),fg="orange",bg="white",command= go_back)
    back.place(x=30,y=30)

    btn1 = Button(menu,text="FILMS",bg="blue",fg="white",font=("Comic Sans MS",25,"bold"), command=lambda: open_category(show_films))
    btn1.place(x=120,y=250,width=600,height=250)
    btn2 = Button(menu,text="SERIES",bg="green",fg="white",font=("Comic Sans MS",25,"bold"), command=lambda: open_category(show_series))
    btn2.place(x=800,y=250,width=600,height=250)
    btn3 =Button(menu,text="COMICS",bg="red",fg="white",font=("Comic Sans MS",25,"bold"), command=lambda: open_category(show_comics))
    btn3.place(x=120,y=550,width=600,height=250)
    btn4 = Button(menu,text="BOOKS",bg="yellow",fg="white",font=("Comic Sans MS",25,"bold"), command=lambda: open_category(show_books))
    btn4.place(x=800,y=550,width=600,height=250)
    btn5 = Button(menu,text="GAME",bg="purple",fg="white",font=("Comic Sans MS",18,"bold"),command=lambda: show_game(menu))
    btn5.place(x=1250,y=30,width=200,height=60)