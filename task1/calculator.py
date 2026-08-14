import tkinter as tk
from tkinter import messagebox

# Function
def calculate():
    try:
        a = float(entry1.get())
        b = float(entry2.get())
        choice = operation.get()

        if choice == "Addition":
            result = a + b
        elif choice == "Subtraction":
            result = a - b
        elif choice == "Multiplication":
            result = a * b
        elif choice == "Division":
            if b != 0:
                result = a / b
            else:
                messagebox.showerror("Error", "Cannot divide by zero")
                return
        else:
            messagebox.showwarning("Warning", "Please select an operation")
            return

        result_label.config(text="Result = " + str(result))

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")


# Main Window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("350x300")

# Heading
tk.Label(root, text="Simple Calculator", font=("Arial", 16, "bold")).pack(pady=10)

# First Number
tk.Label(root, text="Enter First Number").pack()
entry1 = tk.Entry(root)
entry1.pack()

# Second Number
tk.Label(root, text="Enter Second Number").pack()
entry2 = tk.Entry(root)
entry2.pack()

# Operation
operation = tk.StringVar()
operation.set("Addition")

tk.OptionMenu(root, operation,
              "Addition",
              "Subtraction",
              "Multiplication",
              "Division").pack(pady=10)

# Button
tk.Button(root, text="Calculate", command=calculate).pack()

# Result
result_label = tk.Label(root, text="Result = ")
result_label.pack(pady=10)

root.mainloop()