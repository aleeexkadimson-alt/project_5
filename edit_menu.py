from tkinter import *
from tkinter import messagebox
import json

def show_edit_menu(parent):
    edit = Toplevel(parent)
    edit.iconbitmap("icon.ico")
    edit.geometry("1520x1080")
    edit.resizable(False,False)
    edit.title("Edit Menu")

    def go_back():
            edit.destroy()

    title = Label(edit,text= "EDIT MENU", font=("Comic Sans MS",40,"bold"),fg="orange")
    title.pack(pady=35)

    back = Button(edit,text="Back",font=("Comics Sans MS",16,"bold"),fg="orange",bg="white",command= go_back)
    back.place(x=30,y=30)

    category = Label(edit,text="Choose category:",font=("Comic Sans MS",20,"bold"))
    category.pack(pady=15)
    category = StringVar()
    category.set("Books")

    category_menu = OptionMenu(edit,category,"Films","Comics","Books","Series")
    category_menu.config(font=("Comic Sans MS",16),bg="white",fg="orange",width=20)
    category_menu.pack(pady=10)

    name = Entry(edit,font=("Comic Sans MS", 18), width=35)
    name.pack(pady=15)

    text= None
    item= None
    filename= None
    data= None
    description_window = None


    def add_content():
        title_name = name.get().strip()
        selected_category = category.get().lower()

        if title_name == "":
                messagebox.showwarning("Warning", "Enter a title!")
                return
        filename = selected_category + ".json"
        try:
                with open(filename,"r",encoding= "utf-8") as file:
                        data = json.load(file)
                items = data[selected_category]
                for item in items:
                        if item["title"].lower() == title_name.lower():
                                messagebox.showwarning("Warning","this title already exists!")
                                return
                new_item = {
                        "title": title_name,
                        "description":"",
                        "comments":[]
                        }
                items.append(new_item)
                with open(filename,"w",encoding="utf-8") as file:
                        json.dump(data,file,indent=4,ensure_ascii=False)
                        messagebox.showinfo("Success","New content added!")
                name.delete(0,END)
        except Exception as error:
                messagebox.showerror("Error",str(error))
             
    def generate():
           nonlocal text,item,filename,data,description_window
           title_name = name.get().strip()
           selected_category = category.get().lower()

           if title_name == "":
                  messagebox.showwarning("Warning","Enter a title!")
                  return
           filename = selected_category + ".json"
           try:
                  with open(filename,"r",encoding="utf-8") as file:
                         data = json.load(file)
                  items = data[selected_category]
                  for item in items:
                         if item["title"].lower() == title_name.lower():
                                description_window = Toplevel(edit)
                                description_window.geometry("600x400")
                                description_window.title("Description")
                                text= Text(description_window,font=("Comic Sans MS",14))
                                text.pack(padx=20,pady=20,expand=True,fill=BOTH)
                                text.insert("1.0", item["description"])
                                             
           except Exception as error:
                  messagebox.showerror("Error",str(error))

    def save_description():

        description = text.get("1.0",END).strip()
        if description == "":
               messagebox.showwarning("Warning","Write a description!")
               return
        item["description"] = description
        with open (filename,"w",encoding="utf-8") as file:
            json.dump(data,file,indent=4,ensure_ascii=False)
            messagebox.showinfo("Success!","Description saved!")
        description_window.destroy()                                                       









    add = Button(edit,text="Add",font=("Comic Sans MS",18,"bold"),fg="orange",bg="white",width=25,command= add_content)
    add.pack(pady=30)

    generate = Button(edit,text="Generate with Gemini",font=("Comic Sans MS",18,"bold"),fg="orange",bg="white",width=25,command= generate)
    generate.pack(pady=30) 

    save = Button(edit,text="Save Description",font=("Comic Sans MS",15,"bold"),command= save_description)
    save.pack(pady=10,side=BOTTOM)
                                                