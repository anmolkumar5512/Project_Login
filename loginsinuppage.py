import tkinter as tk
from tkinter import messagebox
import openpyxl
import os
from password_checker import  check_password_strength

# Excel file setup
FILE_NAME = "users.xlsx"
 
def init_excel():
    if not os.path.exists(FILE_NAME):
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.append(["Username", "Password"])
        wb.save(FILE_NAME)

def save_user(username, password):
    wb = openpyxl.load_workbook(FILE_NAME)
    ws = wb.active
    ws.append([username, password])
    wb.save(FILE_NAME)

def user_exists(username):
    wb = openpyxl.load_workbook(FILE_NAME)
    ws = wb.active
    for row in ws.iter_rows(min_row=2, values_only=True):
        if row[0] == username:
            return True
    return False

def validate_login(username, password):
    wb = openpyxl.load_workbook(FILE_NAME)
    ws = wb.active
    for row in ws.iter_rows(min_row=2, values_only=True):
        if row[0] == username and row[1] == password:
            return True
    return False

# GUI Pages
def open_signup():
    login_window.destroy()
    signup_screen()

def open_login():
    signup_window.destroy()
    login_screen()

def signup_screen():
    global signup_window
    signup_window = tk.Tk()
    signup_window.title("Sign Up")
    signup_window.geometry("350x300")

    tk.Label(signup_window, text="Create Account", font=("Arial", 16)).pack(pady=10)
    tk.Label(signup_window, text="Username").pack()
    username_entry = tk.Entry(signup_window)
    username_entry.pack()

    tk.Label(signup_window, text="Password").pack()
    password_entry = tk.Entry(signup_window, show="*")
    password_entry.pack()

    def register():
        username = username_entry.get()
        password = password_entry.get()

        if user_exists(username):
            messagebox.showerror("Error", "Username already exists.")
            return

        strength, feedback =  check_password_strength(password)
        if strength in ["Moderate", "Weak", "Extremely Weak"]:
            messagebox.showwarning("Weak Password", f"{strength}\n" + "\n".join(feedback))
            return

        save_user(username, password)
        messagebox.showinfo("Success", "Account created successfully!")
        signup_window.destroy()
        login_screen()

    tk.Button(signup_window, text="Sign Up", command=register).pack(pady=10)
    tk.Button(signup_window, text="Already have an account? Login", command=open_login).pack()
    signup_window.mainloop()

def login_screen():
    global login_window
    login_window = tk.Tk()
    login_window.title("Login")
    login_window.geometry("350x250")

    tk.Label(login_window, text="Login", font=("Arial", 16)).pack(pady=10)
    tk.Label(login_window, text="Username").pack()
    username_entry = tk.Entry(login_window)
    username_entry.pack()

    tk.Label(login_window, text="Password").pack()
    password_entry = tk.Entry(login_window, show="*")
    password_entry.pack()

    

    def login():
        username = username_entry.get()
        password = password_entry.get()
        
        
        if validate_login(username, password):
            # messagebox.showinfo("Success", f"Welcome, {username}!")
            login_window.destroy()
            import login
            login(username)  # Pass the username to the user manual page
        else:
            messagebox.showerror("Error", "Invalid username or password.")

    tk.Button(login_window, text="Login", command=login).pack(pady=10)
    tk.Button(login_window, text="Don't have an account? Sign Up", command=open_signup).pack()
    login_window.mainloop()

# Initialize
init_excel()
login_screen()

    

    
    
    

    
    
    
        