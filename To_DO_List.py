import tkinter as tk
from tkinter import messagebox

tasks = []
filename = "tasks.txt" 
def Todo():
        def add_task():
            task = user_entry.get()
            if task :
                tasks.append(task)
                update_task_list()
                user_entry.delete(0,tk.END)
            else:
                messagebox.showwarning("Input Error", "Please enter a task!")    

        def remove_task():
            try:
                selected_index = listbox_task.curselection()[0]
                task = tasks.pop(selected_index)
                update_task_list()
                messagebox.showinfo("Task Removed",f"Removed {task}")
            except IndexError:
                messagebox.showwarning("Selection Error", "Please select a task to remove")
                
        def save_tasks():
                with open(filename, "w") as f:
                    for task in tasks:
                        f.write(task + "\n")
                messagebox.showinfo("Saved", "Tasks saved to file.")
            
        
        def load_tasks():
            try:
                with open(filename, "r") as f:
                    loaded = [line.strip() for line in f]  
                tasks.clear()
                tasks.extend(loaded)
                update_task_list()
                messagebox.showinfo("Loaded", "Tasks loaded from file.")
            except FileNotFoundError:
                messagebox.showwarning("File Error", "No saved file found.")
                
                        
        def update_task_list():
            listbox_task.delete(0,tk.END)
            for task in tasks:
                listbox_task.insert(tk.END,task) 
                
        def exit():
            root.quit()          

        root = tk.Tk()
        root.title("To-Do List App")
        root.geometry("550x450")
        root.resizable(False, False)

        user_entry = tk.Entry(root,font=("Helvetica",14,"bold"))
        user_entry.pack(pady=10,padx=10,fill=tk.X)

        frame_btn = tk.Frame(root)
        frame_btn.pack(pady=5)

        add_btn = tk.Button(frame_btn,text="Add task",font=("Helvetica",12,"bold"),width=8,command=add_task).pack(side=tk.LEFT,padx=5,)
        add_btn = tk.Button(frame_btn,text="Remove",font=("Helvetica",12,"bold"),width=8,command=remove_task).pack(side=tk.LEFT,padx=5)
        add_btn = tk.Button(frame_btn,text="Save",font=("Helvetica",12,"bold"),width=8,command=save_tasks).pack(side=tk.LEFT,padx=5)
        add_btn = tk.Button(frame_btn,text="Load",font=("Helvetica",12,"bold"),width=8, command=load_tasks).pack(side=tk.LEFT,padx=5)
        add_btn = tk.Button(frame_btn,text="Exit",font=("Helvetica",12,"bold"),width=8,command=exit).pack(side=tk.LEFT,padx=5)
            
        # list_box and scroll_bar

        frame_list = tk.Frame(root)
        frame_list.pack(padx=10,pady=10,fill=tk.BOTH,expand=True)

        scroll_bar = tk.Scrollbar(frame_list)
        scroll_bar.pack(side=tk.RIGHT,fill=tk.Y)


        listbox_task = tk.Listbox(frame_list,height=10,font=("Arial",12),yscrollcommand=scroll_bar.set) 
        listbox_task.pack(side=tk.LEFT,fill=tk.BOTH,expand=True)
        scroll_bar.config(command=listbox_task.yview)

        root.mainloop()
