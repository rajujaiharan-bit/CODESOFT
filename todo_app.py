import tkinter as tk
from tkinter import messagebox, simpledialog

# ------------------ APP CLASS ------------------
class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Enhanced To-Do List")
        self.root.geometry("550x650")
        self.root.configure(bg="white")
        self.root.resizable(False, False)

        self.tasks = []

        # ------------------ TITLE ------------------
        tk.Label(
            root,
            text="TO-DO LIST",
            font=("Helvetica", 26, "bold"),
            bg="white",
            fg="black"
        ).pack(pady=20)

        # ------------------ INPUT AREA ------------------
        input_frame = tk.Frame(root, bg="white", bd=2, relief="groove")
        input_frame.pack(padx=25, pady=10, fill=tk.X)

        self.task_entry = tk.Entry(
            input_frame,
            font=("Helvetica", 15),
            bd=0
        )
        self.task_entry.pack(side=tk.LEFT, padx=12, pady=12, fill=tk.X, expand=True)
        self.task_entry.focus()

        self.add_btn = self.create_button(
            input_frame, "ADD", self.add_task
        )
        self.add_btn.pack(side=tk.RIGHT, padx=10)

        # ------------------ LIST AREA ------------------
        list_frame = tk.Frame(root, bg="white", bd=2, relief="groove")
        list_frame.pack(padx=25, pady=20, fill=tk.BOTH, expand=True)

        self.listbox = tk.Listbox(
            list_frame,
            font=("Helvetica", 14),
            bg="#eef6ff",
            fg="black",
            selectbackground="#1e90ff",
            selectforeground="white",
            bd=0,
            activestyle="none"
        )
        self.listbox.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

        # ------------------ CONTROL BUTTONS ------------------
        control_frame = tk.Frame(root, bg="white")
        control_frame.pack(pady=20)

        self.update_btn = self.create_button(
            control_frame, "UPDATE", self.update_task
        )
        self.update_btn.grid(row=0, column=0, padx=8)

        self.done_btn = self.create_button(
            control_frame, "DONE", self.mark_done
        )
        self.done_btn.grid(row=0, column=1, padx=8)

        self.delete_btn = self.create_button(
            control_frame, "DELETE", self.delete_task
        )
        self.delete_btn.grid(row=0, column=2, padx=8)

    # ------------------ CUSTOM BUTTON ------------------
    def create_button(self, parent, text, command):
        btn = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Helvetica", 12, "bold"),
            fg="white",
            bg="#1e90ff",
            activebackground="#0b5ed7",
            activeforeground="white",
            relief="flat",
            bd=0,
            padx=18,
            pady=10,
            cursor="hand2"
        )

        # Hover effect
        btn.bind("<Enter>", lambda e: btn.config(bg="#1565c0"))
        btn.bind("<Leave>", lambda e: btn.config(bg="#1e90ff"))

        return btn

    # ------------------ FUNCTIONS ------------------
    def add_task(self):
        text = self.task_entry.get().strip()
        if not text:
            messagebox.showwarning("Warning", "Please enter a task")
            return
        self.tasks.append({"text": text, "done": False})
        self.task_entry.delete(0, tk.END)
        self.refresh_tasks()

    def update_task(self):
        if not self.listbox.curselection():
            messagebox.showinfo("Info", "Select a task to update")
            return
        index = self.listbox.curselection()[0]
        new_text = simpledialog.askstring(
            "Update Task",
            "Edit your task:",
            initialvalue=self.tasks[index]["text"]
        )
        if new_text:
            self.tasks[index]["text"] = new_text
            self.refresh_tasks()

    def delete_task(self):
        if not self.listbox.curselection():
            messagebox.showinfo("Info", "Select a task to delete")
            return
        index = self.listbox.curselection()[0]
        self.tasks.pop(index)
        self.refresh_tasks()

    def mark_done(self):
        if not self.listbox.curselection():
            messagebox.showinfo("Info", "Select a task")
            return
        index = self.listbox.curselection()[0]
        self.tasks[index]["done"] = True
        self.refresh_tasks()

    def refresh_tasks(self):
        self.listbox.delete(0, tk.END)
        for task in self.tasks:
            if task["done"]:
                self.listbox.insert(tk.END, "✔ " + task["text"])
                self.listbox.itemconfig(tk.END, fg="green")
            else:
                self.listbox.insert(tk.END, task["text"])
                self.listbox.itemconfig(tk.END, fg="black")


# ------------------ RUN APP ------------------
if __name__ == "__main__":
    root = tk.Tk()
    TodoApp(root)
    root.mainloop()
