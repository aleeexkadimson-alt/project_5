from tkinter import *
from people import show_people
from main_menu import show_main_menu
from edit_menu import show_edit_menu

colors = ["white","red", "blue", "green", "purple", "gray", "pink", "yellow"]
color_index = 0
def show_administrator(window):
    global color_index
    admin = Toplevel(window)
    admin.iconbitmap("icon.ico")
    admin.state("zoomed")
    admin.resizable(False,False)
    admin.title("Alex's Page (Administrator)")
    admin.configure(bg=colors[color_index])
    def go_back():
        admin.destroy()
        window.deiconify()
    color_index = (color_index + 1) % len(colors)
    menu = Label(admin,text="Menu:",fg="orange",font=("Comic Sans MS",35,"bold"))
    menu.pack(pady=30)

    btn1 = Button(admin,text="People",fg="orange",bg="white",font=("Comic Sans MS",20,"bold"),width=20,command= lambda: show_people(admin))
    btn1.pack(pady=20)
    
    
    btn2 = Button(admin, text= "Main menu",fg="orange",bg="white",font=("Comic Sans MS",20,"bold"),width=20,command=lambda: show_main_menu(admin))
    btn2.pack(pady=20)

    btn3 = Button(admin, text= "Edit menu",fg="orange",bg="white",font=("Comic Sans MS",20,"bold"),width=20,command=lambda: show_edit_menu(admin))
    btn3.pack(pady=20)

    btn4 = Button(admin, text= "Exit",fg="orange",bg="white",font=("Comic Sans MS",20,"bold"),width=20,command=go_back)
    btn4.pack(pady=20)
