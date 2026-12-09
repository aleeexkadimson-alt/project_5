from tkinter import *
from tkinter import messagebox
import json
def show_books(parent,role="admin"):
    books = Toplevel(parent)
    books.iconbitmap("icon.ico")
    books.state("zoomed")
    books.resizable(False,False)
    books.title("Films")
    def go_back():
        books.destroy()
        parent.deiconify()

    title = Label(books, text= "ALEX'S PAGE",font=("Comic Sans MS",40,"bold"),fg="orange")
    title.pack(pady=35)


    back = Button(books,text="Back",font=("Comics Sans MS",16,"bold"),fg="orange",bg="white",command= go_back)
    back.place(x=30,y=30)

    with open("books.json", "r") as file:
        data = json.load(file)
    book_names = data["books"]

    def open_book(book):
        messagebox.showinfo("Book",book["title"])
    for book in book_names:

        btn = Button(books,text= book["title"],font=("Comic Sans MS",18,"bold"),bg="white",fg="orange",width=35,height=2,command=lambda book = book: open_book(book))
        btn.pack(pady=8)
