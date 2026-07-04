import tkinter as tk



from Digital_Clock import digi
    

from simple_gui import cal

    
    
from random_number import guess

from  To_DO_List import Todo


root = tk.Tk()
root.title("User Manual App")
root.geometry("550x450")
root.configure(bg="dark blue")

manual_label = tk.Label(root, text="User Manual", font=("Helvetica",18,"bold"),bg="dark blue",fg="black")
manual_label.pack(pady=10)

guidance_label = tk.Label(root, text="This application is designed to help users with the following features.",font=("Helvetica",12,"bold"),bg="dark blue",fg="black")
guidance_label.pack(pady=10)

calc_btn = tk.Button(root, text="Calculator",width=12, font=("Helvetica",12,"bold"),fg="white",bg="black",command=cal)
calc_btn.pack(padx=12)


number_btn = tk.Button(root, text="Number Game",width=12, font=("Helvetica",12,"bold"),fg="white",bg="black",command=guess)
number_btn.pack(pady=12)


clock_btn = tk.Button(root, text="Digital Clock",width=12, font=("Helvetica",12,"bold"),fg="white",bg="black",command=digi)
clock_btn.pack(pady=12)


todo_btn = tk.Button(root, text="To-do List",width=12, font=("Helvetica",12,"bold"),fg="white",bg="black",command=Todo)
todo_btn.pack(pady=12)


root.mainloop()