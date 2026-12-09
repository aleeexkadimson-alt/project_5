from tkinter import *
from tkinter import messagebox
import json
def show_series(parent,role="admin"):
    series = Toplevel(parent)
    series.iconbitmap("icon.ico")
    series.state("zoomed")
    series.resizable(False,False)
    series.title("Series")
    def go_back():
        series.destroy()
        parent.deiconify()
        parent.state("zoomed")

    title = Label(series, text= "ALEX'S PAGE",font=("Comic Sans MS",40,"bold"),fg="orange")
    title.pack(pady=35)

    back = Button(series,text="Back",font=("Comics Sans MS",16,"bold"),fg="orange",bg="white",command= go_back)
    back.place(x=30,y=30)

    with open("series.json", "r") as file:
        data = json.load(file)
    serie_names = data["series"]

    def open_serie(serie):
        serie_page = Toplevel(series)
        serie_page.geometry("1520x1080")
        serie_page.resizable(False,False)
        serie_page.title(serie["title"])
        
        title = Label(serie_page,text=serie["title"],font=("Comic Sans MS",35,"bold"),fg= "orange")
        title.pack(pady=30)
        
        description_title = Label(serie_page,text="Description:",font=("Comic Sans MS",22,"bold"))
        description_title.pack(pady=10)
        
        description = Label(serie_page,text=serie["description"] or "Description will be added later",font=("Comic Sans MS",16,),wraplength=1200)
        description.pack(pady=15)
        
        comments_title = Label(serie_page,text="Comments:",font=("Comic Sans MS",22,"bold"))
        comments_title.pack(pady=20)
        
        if serie["comments"]:
            for comment in serie["comments"]:
                comment_label = Label(serie_page,text= comment,font=("Comic sans MS",15))
                comment_label.pack(pady=5)
        else:
            Label(serie_page,text="No comments yet",font=("Comic sans MS",15)).pack(pady=5)
        
        back = Button(serie_page,text="Back",font=("Comic Sans MS",16,"bold"),fg="orange",command=serie_page.destroy)
        back.place(x=30,y=30)
        
    for serie in serie_names:

        btn = Button(series,text= serie["title"],font=("Comic Sans MS",18,"bold"),bg="white",fg="orange",width=35,height=2,command=lambda serie = serie: open_serie(serie))
        btn.pack(pady=8)
