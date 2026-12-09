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
        parent.state("zoomed")

    title = Label(books, text= "ALEX'S PAGE",font=("Comic Sans MS",40,"bold"),fg="orange")
    title.pack(pady=35)


    back = Button(books,text="Back",font=("Comics Sans MS",16,"bold"),fg="orange",bg="white",command= go_back)
    back.place(x=30,y=30)

    with open("books.json", "r") as file:
        data = json.load(file)
    book_names = data["books"]

    def open_book(book):
        book_page = Toplevel(books)
        book_page.geometry("1520x1080")
        book_page.resizable(False,False)
        book_page.title(book["title"])
        
        title = Label(book_page,text=book["title"],font=("Comic Sans MS",35,"bold"),fg= "orange")
        title.pack(pady=30)
        
        description_title = Label(book_page,text="Description:",font=("Comic Sans MS",22,"bold"))
        description_title.pack(pady=10)
        
        description = Label(book_page,text=book["description"] or "Description will be added later",font=("Comic Sans MS",16,),wraplength=1200)
        description.pack(pady=15)
        
        comments_title = Label(book_page,text="Comments:",font=("Comic Sans MS",22,"bold"))
        comments_title.pack(pady=20)
        
        if book["comments"]:
            for comment in book["comments"]:
                comment_label = Label(book_page,text= comment,font=("Comic sans MS",15))
                comment_label.pack(pady=5)
        else:
            Label(book_page,text="No comments yet",font=("Comic sans MS",15)).pack(pady=5)
        
        back = Button(book_page,text="Back",font=("Comic Sans MS",16,"bold"),fg="orange",command=book_page.destroy)
        back.place(x=30,y=30)
        
    for book in book_names:

        btn = Button(books,text= book["title"],font=("Comic Sans MS",18,"bold"),bg="white",fg="orange",width=35,height=2,command=lambda book = book: open_book(book))
        btn.pack(pady=8)
