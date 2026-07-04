from tkinter import *
import time


def digi():

    def update_time():
        current_time = time.strftime('%H:%M:%S')
        clock_label.config(text=current_time)
        clock_label.after(1000,update_time)



    root = Tk()
    root.title("Digital Clock")
    root.geometry("400x200")
    root.configure(bg="black")

    clock_label = Label(root, font=("Arial", 50, "bold"),background="black",foreground="lime")
    clock_label.pack(anchor="center")


    update_time()
    root.mainloop()