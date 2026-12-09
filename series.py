from tkinter import *
from tkinter import messagebox
import json
def show_series(parent,role="admin"):
    series = Toplevel(parent)
    series.iconbitmap("icon.ico")
    series.geometry("1520x1080")
    series.resizable(False,False)
    series.title("Series")
    def go_back():
        series.destroy()
        parent.deiconify()

    title = Label(series, text= "ALEX'S PAGE",font=("Comic Sans MS",40,"bold"),fg="orange")
    title.pack(pady=35)

    back = Button(series,text="Back",font=("Comics Sans MS",16,"bold"),fg="orange",bg="white",command= go_back)
    back.place(x=30,y=30)

    with open("series.json", "r") as file:
        data = json.load(file)
    serie_names = data["series"]

    def open_serie(serie):
        messagebox.showinfo("Serie",serie["title"])
    for serie in serie_names:

        btn = Button(series,text= serie["title"],font=("Comic Sans MS",18,"bold"),bg="white",fg="orange",width=35,height=2,command=lambda serie = serie: open_serie(serie))
        btn.pack(pady=8)
