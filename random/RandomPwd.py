import tkinter as tk
from tkinter import messagebox
import random
import string

# Function to generate password
def generate_password():
    try:
        length = int(length_entry.get())
        if length <= 0:
            messagebox.showerror("Invalid Input", "Password length must be greater than 0.")
            return
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number for length.")
        return
    
    use_upper = upper_var.get()
    use_lower = lower_var.get()
    use_digits = digits_var.get()
    use_symbols = symbols_var.get()
    
    all_chars = ""
    if use_upper:
        all_chars += string.ascii_uppercase
    if use_lower:
        all_chars += string.ascii_lowercase
    if use_digits:
        all_chars += string.digits
    if use_symbols:
        all_chars += string.punctuation

    if not all_chars:
        messagebox.showwarning("Selection Error", "Please select at least one character type.")
        return

    password = ''.join(random.choice(all_chars) for _ in range(length))
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

# Function to copy password to clipboard
def copy_to_clipboard():
    root.clipboard_clear()
    root.clipboard_append(password_entry.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")

# Main GUI setup
root = tk.Tk()
root.title("🔐 Random Password Generator")
root.geometry("400x350")
root.resizable(False, False)
root.config(bg="#1e1e2f")

# Title label
tk.Label(root, text="Random Password Generator", font=("Arial", 16, "bold"), bg="#1e1e2f", fg="white").pack(pady=10)

# Length input
tk.Label(root, text="Password Length:", bg="#1e1e2f", fg="white").pack()
length_entry = tk.Entry(root, justify="center")
length_entry.pack(pady=5)
length_entry.insert(0, "12")

# Checkboxes
upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
digits_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

tk.Checkbutton(root, text="Include Uppercase (A-Z)", variable=upper_var, bg="#1e1e2f", fg="white", selectcolor="#2e2e3f").pack(anchor="w", padx=60)
tk.Checkbutton(root, text="Include Lowercase (a-z)", variable=lower_var, bg="#1e1e2f", fg="white", selectcolor="#2e2e3f").pack(anchor="w", padx=60)
tk.Checkbutton(root, text="Include Digits (0-9)", variable=digits_var, bg="#1e1e2f", fg="white", selectcolor="#2e2e3f").pack(anchor="w", padx=60)
tk.Checkbutton(root, text="Include Symbols (!@#$...)", variable=symbols_var, bg="#1e1e2f", fg="white", selectcolor="#2e2e3f").pack(anchor="w", padx=60)

# Password output
password_entry = tk.Entry(root, font=("Consolas", 12), justify="center", width=30)
password_entry.pack(pady=15)

# Buttons
tk.Button(root, text="Generate Password", command=generate_password, bg="#4caf50", fg="white", font=("Arial", 10, "bold")).pack(pady=5)
tk.Button(root, text="Copy to Clipboard", command=copy_to_clipboard, bg="#2196f3", fg="white", font=("Arial", 10, "bold")).pack()

# Run the app
root.mainloop()
