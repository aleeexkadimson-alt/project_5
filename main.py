from tkinter import *
from PIL import Image,ImageTk
from tkinter import messagebox
import json
from administrator import show_administrator
from main_menu import show_main_menu

window = Tk()
window.geometry("1520x1080")
window.resizable(False,False)
window.title("Alex's Page")
window.iconbitmap("icon.ico")




def load_special_guests():
    with open("special_guests.json","r") as file:
        data = json.load(file)
        return data["special_guests"]

def save_special_guests(special_guests):
    with open("special_guests.json","w") as file:
        json.dump({"special_guests": special_guests},file,indent=4)

def check_special_guest(login,password):
    special_guests = load_special_guests()

    for guest in special_guests:
        if guest["login"] == login and guest["password"] == password:
            return True
    return False








def open_registration():
    register = Toplevel(window)
    register.geometry("500x400")
    register.title("Special Guest Registration")
    Label(register,text= "Create Account", font= ("Comic Sans MS",22,"bold")).pack(pady=15)
    Label(register, text= "login").pack()
    new_login = Entry(register)
    new_login.pack(pady=5)

    Label(register, text= "password").pack()
    new_password = Entry(register,show= "*")
    new_password.pack(pady=5)

    def create_account():
        login = new_login.get()
        password = new_password.get()
        special_guests = load_special_guests()
        if login == "" or password == "":
            messagebox.showerror("Error!","You should write it correctly!")
            return
        if len(password) < 6:
            messagebox.showerror("Error!","Password must contain at least 6 characters!")
            return
        if len(password) > 6:
            messagebox.showerror("Error!","Password must contain at least 6 characters!")
            return

        for guest in special_guests:
            if guest["login"] == login:
                messagebox.showerror("Error!","This login already exists!")
                return
        special_guests.append({"login": login, "password": password})


        save_special_guests(special_guests)
        messagebox.showinfo("Success","Registration completed!")
        register.destroy()

    create = Button(register,text="Create",fg= "orange",bg="white", font= ("Comic Sans MS",15, "bold"), command= create_account)
    create.pack(pady=30)
          











# def check_special_guest(login,password):
#     special_guests = load_special_guests()

#     for guest in special_guests:
#         if guest["login"] == login and guest["password"] == password:
#             return True
#     return False        


def show_register():
    global photo ,background

    background = Image.open("background.jpeg")
    background= background.resize((1520,1080))
    photo = ImageTk.PhotoImage(background)
    foto = Label(window,image=photo)
    foto.image = photo
    foto.place(x=0,y=0,width=1520,height=1080)






    image = Image.open("photo.jpeg")
    image.resize((700,1000))
    photo = ImageTk.PhotoImage(image)

    foto = Label(window,image = photo)
    foto.image = photo
    foto.place(x=410,y=0,width=700,height=1080)
    def administrator_login():
            name = login_entry.get()
            password = password_entry.get()
            if password == "Password":
                password = ""
    
            if name == "alex" and password == "aleeex753":
                print("the Alex's Page is open")
                messagebox.showinfo("Success!","Welcome back!")
                show_administrator(window)
                window.withdraw()
                
            elif check_special_guest(name,password):
                messagebox.showinfo("Success!","Welcome Special Guest!")
                show_main_menu(window,"special_guest")
                window.withdraw()
            elif name != "" and password == "":
                messagebox.showinfo("Success!","Welcome Guest!")
                show_main_menu(window,"guest")
                window.withdraw()
            else:
                 messagebox.showerror("Error!","Wrong login or password")
    
    name = Label(window, text = "Alex's Page", fg= "orange", font=("Comic Sans MS",32,"bold"))
    name.place(x=560,y=100,width=400,height=65)

    login_btn = Button(window,text = "Login", fg = "orange",bg="white",font=("Comic Sans MS",15,"bold"))
    login_btn.place(x=470,y=280,width=140,height=50)

    password_btn = Button(window,text="Password",fg ="orange",bg="white", font = ("Comic Sans MS",15,"bold"))
    password_btn.place(x=470,y=390,width=140,height=50)

    btn3 = Button(window, text = "Stat",fg="orange",bg= "white",width =17 ,font= ("Comic Sans MS",17,"bold"), command= administrator_login)
    btn3.place(x= 560,y=520,width=400,height=60)

    register = Button(window,text="Register",fg= "orange",bg="white", font= ("Comic Sans MS",16, "bold"), command= open_registration)
    register.place(x=560,y=610,width=400,height=60) 

    exit = Button(window,text="Exit",fg="orange",bg="white",font=("Comic Sans MS", 15,"bold"),width = 17,command= window.destroy)
    exit.place(x=20,y=20)

    login_entry = Entry(window,fg="gray",font =("Comic Sans MS",20,"bold"))
    login_entry.insert(0,"Login")
    login_entry.place(x=630,y=280,width=400,height=50)

    password_entry = Entry(window,fg = "gray", font = ("Comic Sans MS",20,"bold"))
    password_entry.insert(0,"Password")
    password_entry.place(x=630,y=390,width=400,height=50)
        
    

    def clear_login(window):
        if login_entry.get() == "Login":
            login_entry.delete(0,END)
            login_entry.config(fg = "black")
    login_entry.bind("<FocusIn>",clear_login)

    def clear_password(window):
        if password_entry.get() == "Password":
            password_entry.delete(0,END)
            password_entry.config(fg = "black", show= "*")
    password_entry.bind("<FocusIn>",clear_password)
            


show_register()
mainloop()