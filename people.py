from tkinter import *
from tkinter import messagebox
import json
def show_people(admin):

    people = Toplevel(admin)
    people.iconbitmap("icon.ico")
    people.geometry("600x400")
    people.title("People")
    
    with open("special_guests.json","r") as file:
        data = json.load(file)
    special_guests = data["special_guests"]
    data["special_guests"]

    title = Label(people,text="Special Guests", font=("Comic Sans MS",25,"bold"))
    title.pack(pady=20)

    count = Label(people,text="",font=("Comic Sans MS",22, "bold"))
    count.pack(pady= 10)

    list_frame = Frame(people)
    list_frame.pack(pady=5)

    def show_list():
        for widget in list_frame.winfo_children():
            widget.destroy()

        for guest  in special_guests:
            name = Label(list_frame,text=guest["login"],font=("Comic Sans MS",15))
            name.pack(pady=3)
        count.config(text=(f"Total: {len(special_guests)}"))
        

    name_entry = Entry(people,font=("Comic Sans MS",15),justify=LEFT)
    name_entry.pack(pady=15)
    name_entry.insert(0,"Entry login")

    def delete_guest():
        login = name_entry.get().strip()
        if not login or login == "Enter login":
            messagebox.showwarning("Warning","Enter a login!")
            return

        for guest in special_guests:
            if guest["login"] == login:
                special_guests.remove(guest)
                data["special_guests"] = special_guests
                with open("special_guests.json","w") as file:
                    json.dump(data, file, indent=4)
                show_list()
                name_entry.delete(0,END)
                messagebox.showinfo("Success1", "Guest deleted!")
                return
        messagebox.showerror("Error","Guest not found!")
    btn1 = Button(people,text="Delete",font=("Comic Sans MS",15,"bold"),fg="white",bg="red",command=delete_guest)
    btn1.pack(pady=10)
    show_list()
    