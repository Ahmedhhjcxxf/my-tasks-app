import tkinter as tk

root = tk.Tk()
root.title("Ahmed Tasks App")
root.geometry("350x500")

tasks = []

def add_task():
    task = entry.get()
    if task:
        tasks.append(task)
        listbox.insert(tk.END, "• " + task)
        entry.delete(0, tk.END)

label = tk.Label(root, text="--- Ahmed Tasks App ---", font=("Arial", 14))
label.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 12), width=25)
entry.pack(pady=5)

button = tk.Button(root, text="Add Task", command=add_task, bg="green", fg="white", font=("Arial", 12))
button.pack(pady=5)

listbox = tk.Listbox(root, font=("Arial", 12), width=30, height=15)
listbox.pack(pady=10)

root.mainloop()

