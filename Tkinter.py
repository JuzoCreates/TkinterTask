import tkinter as tk
from tkinter import ttk
import random
import string
import pyperclip  # Для копирования в буфер обмена

def generate_password():
    try:
        length = int(length_var.get())
        if length < 8 or length > 64:
            raise ValueError
    except ValueError:
        result_var.set("Invalid length (8-64)")
        return

    characters = []
    if use_letters.get(): characters.extend(string.ascii_letters)
    if use_digits.get(): characters.extend(string.digits)
    if use_symbols.get(): characters.extend(string.punctuation)
    
    if not characters:
        result_var.set("Select at least one character type")
        return

    password = ''.join(random.choice(characters) for _ in range(length))
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)
    result_var.set(f"Generated {length}-char password")

def copy_to_clipboard():
    pyperclip.copy(password_entry.get())
    result_var.set("Password copied!")

root = tk.Tk()
root.title("Advanced Password Generator")
root.resizable(False, False)

# Variables
length_var = tk.StringVar(value="16")
use_letters = tk.BooleanVar(value=True)
use_digits = tk.BooleanVar(value=True)
use_symbols = tk.BooleanVar(value=True)
result_var = tk.StringVar()

# Main frame
main_frame = ttk.Frame(root, padding="10")
main_frame.pack()

# Password length control
length_frame = ttk.Frame(main_frame)
length_frame.pack(fill=tk.X, pady=5)
ttk.Label(length_frame, text="Length (8-64):").pack(side=tk.LEFT)
length_entry = ttk.Entry(length_frame, textvariable=length_var, width=5)
length_entry.pack(side=tk.LEFT, padx=5)

# Character types
types_frame = ttk.LabelFrame(main_frame, text="Character Types", padding=5)
types_frame.pack(fill=tk.X, pady=5)
ttk.Checkbutton(types_frame, text="Letters", variable=use_letters).pack(anchor=tk.W)
ttk.Checkbutton(types_frame, text="Digits", variable=use_digits).pack(anchor=tk.W)
ttk.Checkbutton(types_frame, text="Symbols", variable=use_symbols).pack(anchor=tk.W)

# Password entry
password_entry = ttk.Entry(main_frame, font=('Courier New', 12), width=40)
password_entry.pack(pady=10)

# Buttons frame
buttons_frame = ttk.Frame(main_frame)
buttons_frame.pack(fill=tk.X, pady=5)
generate_btn = ttk.Button(buttons_frame, text="Generate", command=generate_password)
generate_btn.pack(side=tk.LEFT, padx=2)
copy_btn = ttk.Button(buttons_frame, text="Copy", command=copy_to_clipboard)
copy_btn.pack(side=tk.LEFT, padx=2)

# Status bar
ttk.Label(main_frame, textvariable=result_var, foreground="blue").pack()

root.mainloop()