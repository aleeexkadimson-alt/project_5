from tkinter import *
from tkinter import messagebox
import json
def show_films(parent, role="admin"):
    films = Toplevel(parent)
    films.iconbitmap("icon.ico")
    films.state("zoomed")
    films.resizable(False,False)
    films.title("Films")
    def go_back():
        films.destroy()
        parent.deiconify()
        parent.state("zoomed")

    title = Label(films, text= "ALEX'S PAGE",font=("Comic Sans MS",40,"bold"),fg="orange")
    title.pack(pady=35)
 
    back = Button(films,text="Back",font=("Comics Sans MS",16,"bold"),fg="orange",bg="white",command= go_back)
    back.place(x=30,y=30)

    with open("films.json", "r") as file:
        data = json.load(file)
    film_names = data["films"]

    def open_film(film):
        film_page = Toplevel(films)
        film_page.geometry("1520x1080")
        film_page.resizable(False,False)
        film_page.title(film["title"])

        title = Label(film_page,text=film["title"],font=("Comic Sans MS",35,"bold"),fg= "orange")
        title.pack(pady=30)

        description_title = Label(film_page,text="Description:",font=("Comic Sans MS",22,"bold"))
        description_title.pack(pady=10)

        description = Label(film_page,text=film["description"] or "Description will be added later",font=("Comic Sans MS",16,),wraplength=1200)
        description.pack(pady=15)

        comments_title = Label(film_page,text="Comments:",font=("Comic Sans MS",22,"bold"))
        comments_title.pack(pady=20)

        if film["comments"]:
            for comment in film["comments"]:
                comment_label = Label(film_page,text= comment,font=("Comic sans MS",15))
                comment_label.pack(pady=5)
        else:
            Label(film_page,text="No comments yet",font=("Comic sans MS",15)).pack(pady=5)

        back = Button(film_page,text="Back",font=("Comic Sans MS",16,"bold"),fg="orange",command=film_page.destroy)
        back.place(x=30,y=30)


    for film in film_names:

        btn = Button(films,text= film["title"],font=("Comic Sans MS",18,"bold"),bg="white",fg="orange",width=35,height=2,command=lambda film = film: open_film(film))
        btn.pack(pady=8)
