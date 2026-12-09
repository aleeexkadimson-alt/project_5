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
        parent.state("zoomed")

    title = Label(comics, text= "ALEX'S PAGE",font=("Comic Sans MS",40,"bold"),fg="orange")
    title.pack(pady=35)

    back = Button(comics,text="Back",font=("Comics Sans MS",16,"bold"),fg="orange",bg="white",command= go_back)
    back.place(x=30,y=30)

    with open("comics.json", "r") as file:
        data = json.load(file)
    comic_names = data["comics"]

    def open_comic(comic):
        comic_page = Toplevel(comics)
        comic_page.geometry("1520x1080")
        comic_page.resizable(False,False)
        comic_page.title(comic["title"])
        
        title = Label(comic_page,text=comic["title"],font=("Comic Sans MS",35,"bold"),fg= "orange")
        title.pack(pady=30)
        
        description_title = Label(comic_page,text="Description:",font=("Comic Sans MS",22,"bold"))
        description_title.pack(pady=10)
        
        description = Label(comic_page,text=comic["description"] or "Description will be added later",font=("Comic Sans MS",16,),wraplength=1200)
        description.pack(pady=15)
        
        comments_title = Label(comic_page,text="Comments:",font=("Comic Sans MS",22,"bold"))
        comments_title.pack(pady=20)
        
        if comic["comments"]:
            for comment in comic["comments"]:
                comment_label = Label(comic_page,text= comment,font=("Comic sans MS",15))
                comment_label.pack(pady=5)
        else:
            Label(comic_page,text="No comments yet",font=("Comic sans MS",15)).pack(pady=5)
        
        back = Button(comic_page,text="Back",font=("Comic Sans MS",16,"bold"),fg="orange",command=comic_page.destroy)
        back.place(x=30,y=30)
        
        
    for comic in comic_names:

        btn = Button(comics,text= comic["title"],font=("Comic Sans MS",18,"bold"),bg="white",fg="orange",width=35,height=2,command=lambda comic = comic: open_comic(comic))
        btn.pack(pady=8)
