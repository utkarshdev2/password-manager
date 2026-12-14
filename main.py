from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def password_generator():   
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_letters = [random.choice(letters) for _ in range(nr_letters)]
    password_symbols = [random.choice(symbols) for _ in range(nr_symbols)]
    password_numbers = [random.choice(numbers) for _ in range(nr_numbers)]

    password_list = password_letters + password_symbols + password_numbers

    random.shuffle(password_list)

    password = "".join(password_list)
    password_label_input.insert(0, password)
    pyperclip.copy(password)
    
# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_informaton():
    website = website_input.get()
    email = email_username_input.get()
    password = password_label_input.get()
    new_data = {
        website: {
            "email": email,
            "password": password
        }
    }

    if len(website) == 0 or len(email) == 0 or len(password) == 0:
        messagebox.showerror("Error", "Add some info.")
    else:
        #try to open and read JSON file
        try:
            with open("myData.json", "r") as data_file:
                data = json.load(data_file)
        #if file doesn't exist, then make a new JSON file        
        except FileNotFoundError:
            with open("MyData.json", "w") as data_file:
                json.dump(new_data, data_file, indent=4)
        #If file does exist, update with new data
        else:
            data.update(new_data)

            with open("myData.json", "w") as data_file:
                json.dump(data, data_file, indent=4)
        #regardless of file existing or not, delete the entries
        finally:
            website_input.delete(0, END)
            password_label_input.delete(0, END)

# ---------------------------- SEARCH FUNCTION ------------------------------- #    

def search():
    #for website in data, fetch the entry if it exists in a dialogue box
    lookup_website = website_input.get()

    #If search clicked with no input, error
    # if lookup_website == "":
    #     messagebox.showerror("Error", "Please enter a website to search")
    
    try:
        with open("myData.json", "r") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        messagebox.showerror("Error", "No file found.")
    else:
        try:
            fetched = data[lookup_website]
        except KeyError:
            messagebox.showerror("Error", "Please enter a valid website to search")
        else:
            messagebox.showinfo(title=lookup_website, message=f"Email: {fetched['email']}\nPassword: {fetched['password']}")
    
# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

logoPic = PhotoImage(file="logo.png")
canvas = Canvas(width=200, height=200)
canvas.create_image(100, 100, image=logoPic)
canvas.grid(column=1, row=0)

#Labels
website_label = Label(text="Website:")
website_label.grid(column=0, row=1)
email_username_label = Label(text="Email/Username:")
email_username_label.grid(column=0, row=2)
password_label = Label(text="Password:")
password_label.grid(column=0, row=3)

#Entries
website_input = Entry(width=21)
website_input.grid(column=1, row=1)
website_input.focus()

email_username_input = Entry(width=35)
email_username_input.grid(column=1, row=2, columnspan=2)
email_username_input.insert(END, "example@gmail.com")

password_label_input = Entry(width=19)
password_label_input.grid(column=1, row=3)

#buttons
generate_pass_button = Button(text="Generate Password", command=password_generator)
generate_pass_button.grid(column=2, row=3)

add_button = Button(text="Add", width=29, command=save_informaton)
add_button.grid(column=1, row=4, columnspan=2)

search_button = Button(text="Search", width=10, command=search)
search_button.grid(column=2, row=1)

window.mainloop()