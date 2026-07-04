import tkinter as tk
from tkinter import messagebox
import random

secret_number = random.randint(1, 100)
Attempt = 0

def guess():
    

        def check_number():
            global secret_number,Attempt
            
            try:
                user = int(entry_box.get())
                Attempt +=1
                
                if user < secret_number:
                    feedback.config(text="To low, try again")
                    print("To low, try again ")
                elif user > secret_number:
                    feedback.config(text="To High, try again")
                    print("To High, try again")
                else :
                    feedback.config(text=f"Congratulatios, you are win in attempt {Attempt}",fg="red")
                    print(f"congratulations you are win {Attempt}")

            
            except ValueError:
                feedback.config(text="Invalid input please enter correct")


        root = tk.Tk()
        root.title("Guessing number game")
        root.geometry("400x250")

        user_label = tk.Label(root, text="Enter a guessing Number 1 to 100 ", font=("Helvetica",14,"bold"))
        user_label.pack(pady=8)

        entry_box = tk.Entry(root, font=("Helvetica",12))
        entry_box.pack(padx=8,pady=12)

        btn = tk.Button(root, text="Check number" , font=("Helvetica",12,"bold"),command=check_number)
        btn.pack(pady=12)

        feedback = tk.Label(root, text="", font=("Helvetica",14,"bold"))
        feedback.pack(pady=10)

        root.mainloop()