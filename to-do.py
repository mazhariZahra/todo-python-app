import tkinter as tk
import os
from tkinter import simpledialog
from tkinter import messagebox

FILE_NAME = "tasks.txt"

def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            tasks = file.readlines()
            for task in tasks:
                tasks_listbox.insert(tk.END, task.strip())

def save_tasks():
    tasks = tasks_listbox.get(0, tk.END)
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")

def add_task():
    task = entry.get()
    if task:
        tasks_listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
        save_tasks()

def delete_task():
    selected_task_index = tasks_listbox.curselection()
    if selected_task_index:
        tasks_listbox.delete(selected_task_index)
        save_tasks()

def toggle_done(event):
    selected_task_index = tasks_listbox.curselection()
    if selected_task_index:
        task_text = tasks_listbox.get(selected_task_index)
        if task_text.startswith("✔ "):
            task_text = task_text[2:]  # حذف علامت ✔
        else:
            task_text = "✔ " + task_text  # اضافه کردن ✔

        tasks_listbox.delete(selected_task_index)
        tasks_listbox.insert(selected_task_index, task_text)
        save_tasks()

def edit_task():
    selected_task_index = tasks_listbox.curselection()
    if selected_task_index:
        old_task = tasks_listbox.get(selected_task_index)
        # حذف علامت ✔ (اگر وجود داشته باشه) قبل از ویرایش
        prefix = "✔ " if old_task.startswith("✔ ") else ""
        old_task = old_task[2:] if prefix else old_task
        new_task = simpledialog.askstring("ویرایش کار", "کار جدید:", initialvalue=old_task)
        if new_task:
            tasks_listbox.delete(selected_task_index)
            tasks_listbox.insert(selected_task_index, prefix + new_task)
            save_tasks()

def delete_all_tasks():
    confirm = tk.messagebox.askyesno("تایید حذف", "آیا مطمئنی می‌خوای همه کارها حذف بشن؟")
    if confirm:
        tasks_listbox.delete(0, tk.END)
        save_tasks()

def sort_tasks():
    tasks = tasks_listbox.get(0, tk.END)
    undone_tasks = [task for task in tasks if not task.startswith("✔ ")]
    done_tasks = [task for task in tasks if task.startswith("✔ ")]
    
    tasks_listbox.delete(0, tk.END)
    for task in undone_tasks + done_tasks:
        tasks_listbox.insert(tk.END, task)
    
    save_tasks()

# پنجره اصلی
root = tk.Tk()
root.title("برنامه مدیریت کارهای روزانه")
root.geometry("400x450")
root.configure(bg="#f0f0f0")

entry = tk.Entry(root, width=30, font=("B Nazanin", 14))
entry.pack(pady=10)

add_button = tk.Button(root, text="افزودن کار", command=add_task, bg="#4CAF50", fg="white", font=("B Nazanin", 12), activebackground="#45a049")
add_button.pack()

delete_button = tk.Button(root, text="حذف کار انتخاب‌شده", command=delete_task, bg="#f44336", fg="white", font=("B Nazanin", 12), activebackground="#d32f2f")
delete_button.pack(pady=5)

edit_button = tk.Button(root, text="ویرایش کار انتخاب‌شده", command=edit_task, bg="#2196F3", fg="white", font=("B Nazanin", 12), activebackground="#1976D2")
edit_button.pack(pady=5)

delete_all_button = tk.Button(root, text="حذف همه کارها", command=delete_all_tasks, fg="white", bg="#e91e63", font=("B Nazanin", 12), activebackground="#c2185b")
delete_all_button.pack(pady=5)

sort_button = tk.Button(root, text="مرتب‌سازی کارها", command=sort_tasks, bg="#9c27b0", fg="white", font=("B Nazanin", 12), activebackground="#7b1fa2")
sort_button.pack(pady=5)

tasks_listbox = tk.Listbox(root, width=50, height=15, font=("B Nazanin", 14), fg="#333", bg="#fff", selectbackground="#6fa8dc")
tasks_listbox.pack(pady=20)


# رویدادها
tasks_listbox.bind("<Double-Button-1>", toggle_done)

# بارگذاری کارها
load_tasks()

# اجرای برنامه
root.mainloop()
