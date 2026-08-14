import tkinter as tk
from tkinter import messagebox
import random
import string

# Function to generate password
def generate_password():
    try:
        length = int(length_entry.get())

        if length <= 0:
            messagebox.showerror("Error", "Enter a valid length")
            return

        characters = string.ascii_letters + string.digits + string.punctuation
        password = "".join(random.choice(characters) for _ in range(length))

        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)

    except ValueError:
        messagebox.showerror("Error", "Please enter a number")


# Main Window
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x250")
root.resizable(False, False)

# Heading
tk.Label(root, text="Password Generator",
         font=("Arial", 16, "bold")).pack(pady=10)

# Password Length
tk.Label(root, text="Enter Password Length").pack()

length_entry = tk.Entry(root)
length_entry.pack(pady=5)

# Generate Button
tk.Button(root, text="Generate Password",
          command=generate_password).pack(pady=10)

# Result
password_entry = tk.Entry(root, width=35)
password_entry.pack(pady=5)

# Exit Button
tk.Button(root, text="Exit", command=root.destroy).pack(pady=10)

root.mainloop()