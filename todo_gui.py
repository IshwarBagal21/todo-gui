import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("To-Do List App")
root.geometry("400x500")

# Input
entry = tk.Entry(root, width=30, font=("Arial", 12))
entry.pack(pady=10)

# Functions
def add_task():
    task = entry.get()
    if task:
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)

def delete_task():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
    except:
        messagebox.showwarning("Warning", "Select a task")

# Buttons
btn_frame = tk.Frame(root)
btn_frame.pack(pady=5)

tk.Button(btn_frame, text="Add Task", width=15, command=add_task).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="Delete Task", width=15, command=delete_task).pack(side=tk.LEFT, padx=5)

# LISTBOX (FIXED)
listbox = tk.Listbox(root, width=40, height=15, font=("Arial", 12))
listbox.pack(pady=20)

root.mainloop()