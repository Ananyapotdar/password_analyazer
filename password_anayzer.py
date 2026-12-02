import tkinter as tk
import re

def check_password():

    password = entry.get()

    if password == "":
        result_label.config(text="Please enter password", fg="red")
        return

    score = 0

    if len(password) >= 8:
        score += 1

   
    if re.search("[A-Z]", password):
        score += 1

    if re.search("[a-z]", password):
        score += 1

    if re.search("[0-9]", password):
        score += 1


    if re.search("[@#$!&*]", password):
        score += 1

    if score <= 2:
        result = "Weak Password"
        color = "red"

    elif score <= 4:
        result = "Medium Password"
        color = "orange"

    else:
        result = "Strong Password"
        color = "green"

    result_label.config(text=result, fg=color)


def clear_password():
    entry.delete(0, tk.END)
    result_label.config(text="")

root = tk.Tk()

root.title("Password Strength Analyzer")
root.geometry("400x400")
root.configure(bg="lightblue")

heading = tk.Label(
    root,
    text="Password Strength Analyzer",
    font=("Arial", 16, "bold"),
    bg="lightblue"
)
heading.pack(pady=20)

label = tk.Label(
    root,
    text="Enter your password:",
    font=("Arial", 12),
    bg="lightblue"
)
label.pack()

entry = tk.Entry(
    root,
    width=30,
    show="*",
    font=("Arial", 12)
)
entry.pack(pady=15)

check_button = tk.Button(
    root,
    text="Check Password",
    command=check_password,
    bg="blue",
    fg="white"
)
check_button.pack(pady=10)

# Result label
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 14, "bold"),
    bg="lightblue"
)
result_label.pack(pady=20)

# Clear button
clear_button = tk.Button(
    root,
    text="Clear",
    command=clear_password
)
clear_button.pack()

# Run application
root.mainloop()