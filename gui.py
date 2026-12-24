import tkinter as tk
from tkinter import messagebox

course_name = "Python негіздері"   # курс атауы
capacity = 2                       # орын саны
students = []                      # студенттер


def refresh():
    listbox.delete(0, tk.END)
    for name in students:
        listbox.insert(tk.END, name)
    places.config(text=f"Бос орын: {capacity - len(students)} / {capacity}")


def enroll():
    name = entry.get().strip()
    if not name:
        messagebox.showwarning("Қате", "Студенттің атын жазыңыз")
    elif name in students:
        messagebox.showwarning("Қате", f"{name} курсқа тіркелген")
    elif len(students) >= capacity:
        messagebox.showwarning("Орын жоқ", f"Орын жоқ: {name}")
    else:
        students.append(name)
        entry.delete(0, tk.END)
        refresh()


def cancel():
    selected = listbox.curselection()
    if not selected:
        messagebox.showwarning("Қате", "Тізімнен студентті таңдаңыз")
        return
    students.remove(listbox.get(selected[0]))
    refresh()


root = tk.Tk()
root.title("Курсқа тіркелу жүйесі")
root.geometry("360x400")

tk.Label(root, text=course_name, font=("Arial", 16, "bold")).pack(pady=10)
tk.Label(root, text="Студенттің аты:").pack()

entry = tk.Entry(root, width=30)
entry.pack(pady=5)
entry.bind("<Return>", lambda event: enroll())

tk.Button(root, text="Тіркелу", width=20, command=enroll).pack(pady=5)

listbox = tk.Listbox(root, width=30, height=8)
listbox.pack(pady=5)

tk.Button(root, text="Бас тарту", width=20, command=cancel).pack(pady=5)

places = tk.Label(root)
places.pack(pady=5)

refresh()
root.mainloop()
