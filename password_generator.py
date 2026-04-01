# Password Generator with GUI and Security Validation
# Created by: Student

import random
import string
import tkinter as tk
from tkinter import messagebox

def generate_password():
    try:
        length = int(entry_length.get())
    except:
        messagebox.showerror("Error", "Enter valid number!")
        return

    # 🔒 Minimum length validation
    if length < 8:
        messagebox.showwarning("Warning", "Password must be at least 8 characters long!")
        return

    characters = ""

    if var_lower.get():
        characters += string.ascii_lowercase
    if var_upper.get():
        characters += string.ascii_uppercase
    if var_digits.get():
        characters += string.digits
    if var_symbols.get():
        characters += string.punctuation

    if characters == "":
        messagebox.showwarning("Warning", "Select at least one option!")
        return

    password = "".join(random.choice(characters) for _ in range(length))
    result_var.set(password)


def copy_password():
    root.clipboard_clear()
    root.clipboard_append(result_var.get())
    messagebox.showinfo("Copied", "Password copied!")


# 🔄 Reset function
def reset_all():
    entry_length.delete(0, tk.END)
    var_lower.set(0)
    var_upper.set(0)
    var_digits.set(0)
    var_symbols.set(0)
    result_var.set("")


# 🔙 Back function
def go_back():
    reset_all()   # or root.destroy() if needed


# main window
root = tk.Tk()
root.title("Password Generator")
root.geometry("380x450")
root.config(bg="#1e1e2f")

# main frame
frame = tk.Frame(root, bg="#2c2c3e")
frame.place(relx=0.5, rely=0.5, anchor="center", width=320, height=390)

# title
tk.Label(frame, text="Password Generator", font=("Arial", 14, "bold"),
         bg="#2c2c3e", fg="white").pack(pady=10)

# length input
tk.Label(frame, text="Enter Length", bg="#2c2c3e", fg="white").pack()
entry_length = tk.Entry(frame, justify="center")
entry_length.pack(pady=5)

# options
var_lower = tk.IntVar()
var_upper = tk.IntVar()
var_digits = tk.IntVar()
var_symbols = tk.IntVar()

tk.Checkbutton(frame, text="Lowercase", variable=var_lower, bg="#2c2c3e", fg="white", selectcolor="#2c2c3e").pack(anchor="w", padx=40)
tk.Checkbutton(frame, text="Uppercase", variable=var_upper, bg="#2c2c3e", fg="white", selectcolor="#2c2c3e").pack(anchor="w", padx=40)
tk.Checkbutton(frame, text="Numbers", variable=var_digits, bg="#2c2c3e", fg="white", selectcolor="#2c2c3e").pack(anchor="w", padx=40)
tk.Checkbutton(frame, text="Symbols", variable=var_symbols, bg="#2c2c3e", fg="white", selectcolor="#2c2c3e").pack(anchor="w", padx=40)

# generate + copy buttons
tk.Button(frame, text="Generate", bg="#6a5acd", fg="white",
          command=generate_password).pack(pady=8)

tk.Button(frame, text="Copy", bg="#00b894", fg="white",
          command=copy_password).pack(pady=5)

# result display
result_var = tk.StringVar()
tk.Entry(frame, textvariable=result_var, justify="center",
         font=("Arial", 11)).pack(pady=10)

# bottom buttons (Left-Right layout)
bottom_frame = tk.Frame(frame, bg="#2c2c3e")
bottom_frame.pack(fill="x", pady=10)

tk.Button(bottom_frame, text="Back", bg="#d63031", fg="white",
          command=go_back).pack(side="left", padx=20)

tk.Button(bottom_frame, text="Reset", bg="#0984e3", fg="white",
          command=reset_all).pack(side="right", padx=20)

# run
root.mainloop()