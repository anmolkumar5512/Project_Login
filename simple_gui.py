import tkinter as tk 
from tkinter import messagebox

def cal():
        def calculate():
            try:
                num1 = float(entry_num1.get()) 
                num2 = float(entry_num2.get())
                operation = operation_var.get()
                
                if operation == '1':
                    result = num1 + num2 
                    result_label.config(text=f"Result: {result}")
                elif operation == '2':
                    result = num1 - num2
                    result_label.config(text=f"Result: {result}")
                elif operation == '3':
                    result = num1 * num2
                    result_label.config(text=f"Result: {result}")
                elif operation == '4':
                    if num2 != 0:
                        result = num1 / num2
                        result_label.config(text=f"Result: {result}")
                    else:
                        messagebox.showerror("Error", "Division by zero is not allowed.")
                else:
                    messagebox.showerror("Error", "Please select a valid operation.")
            except ValueError:
                messagebox.showerror("Error", "Please enter valid numbers.")
                
        root = tk.Tk()
        root.title("python GUI calculator")
        root.geometry("400x450")
        root.configure(bg="sky blue")

        tk.Label(root, text="Welcome to the Python GUI Calculator!",font=("Arial",14), bg="sky blue",fg="black").pack(pady=10)

        frame = tk.Frame(root)
        frame.pack(pady=10)
        frame.configure(bg="sky blue")

        tk.Label(frame, text="Enter first number:",font=("Arial",14), bg="sky blue",fg="black").grid(row=0, column=0, padx=5, pady=5)
        entry_num1 = tk.Entry(frame)
        entry_num1.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame, text="Enter second number:",font=("Arial",14), bg="sky blue",fg="black").grid(row=1, column=0, padx=5, pady=5)
        entry_num2 = tk.Entry(frame)
        entry_num2.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(root, text="Select Operation:",font=("Arial",14), bg="sky blue",fg="black").pack()

        operation_var = tk.StringVar(value="")
        operation_var.set(None)

        operations = [("Addition (+)","1"),
                ("Subtraction (-)", "2"),
                    ("Multiplication (*)", "3"),
        ("Division (/)", "4")]

        for text, value in operations:
            tk.Radiobutton(root, text=text, variable=operation_var, value=value).pack(anchor=tk.W)

        tk.Button(root, text="Calculate",font=("Arial", 12), bg="sky blue",fg="black",command=calculate).pack(pady=10)

        result_label = tk.Label(root, text="Result: ", font=("Arial", 12), bg="sky blue",fg="black")
        result_label.pack()

        root.mainloop()
        
                
        
        