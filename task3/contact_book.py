import tkinter as tk
from tkinter import messagebox

contacts = {}

# Add Contact
def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()

    if name and phone:
        contacts[name] = phone
        messagebox.showinfo("Success", "Contact Added Successfully")
        name_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Enter Name and Phone Number")

# Search Contact
def search_contact():
    name = name_entry.get()

    if name in contacts:
        result_label.config(text=f"Phone: {contacts[name]}")
    else:
        result_label.config(text="Contact Not Found")

# Delete Contact
def delete_contact():
    name = name_entry.get()

    if name in contacts:
        del contacts[name]
        messagebox.showinfo("Success", "Contact Deleted")
        result_label.config(text="")
    else:
        messagebox.showwarning("Warning", "Contact Not Found")


# Main Window
root = tk.Tk()
root.title("Contact Book")
root.geometry("400x350")
root.resizable(False, False)

# Heading
tk.Label(root, text="Contact Book",
         font=("Arial", 16, "bold")).pack(pady=10)

# Name
tk.Label(root, text="Enter Name").pack()
name_entry = tk.Entry(root, width=30)
name_entry.pack()

# Phone Number
tk.Label(root, text="Enter Phone Number").pack()
phone_entry = tk.Entry(root, width=30)
phone_entry.pack(pady=5)

# Buttons
tk.Button(root, text="Add Contact",
          command=add_contact).pack(pady=5)

tk.Button(root, text="Search Contact",
          command=search_contact).pack(pady=5)

tk.Button(root, text="Delete Contact",
          command=delete_contact).pack(pady=5)

# Result
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

# Exit
tk.Button(root, text="Exit",
          command=root.destroy).pack(pady=10)

root.mainloop()