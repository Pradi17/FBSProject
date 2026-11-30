"""Entry point for the Tkinter GUI version."""
import tkinter as tk
from tkinter import messagebox
from auth import ensure_demo_admin, authenticate
from gui.dashboard import Dashboard

class LoginWindow:
    def __init__(self, root):
        self.root = root
        root.title("SIMS - Login")
        root.geometry("380x270")
        root.resizable(False, False)
        tk.Label(root, text="SMART INSTITUTE", font=("Arial", 18, "bold")).pack(pady=(22, 5))
        tk.Label(root, text="Management System").pack(pady=(0, 15))
        form = tk.Frame(root)
        form.pack()
        tk.Label(form, text="Username").grid(row=0, column=0, sticky="w", padx=5, pady=7)
        self.username = tk.Entry(form, width=25)
        self.username.grid(row=0, column=1, pady=7)
        tk.Label(form, text="Password").grid(row=1, column=0, sticky="w", padx=5, pady=7)
        self.password = tk.Entry(form, width=25, show="*")
        self.password.grid(row=1, column=1, pady=7)
        tk.Button(root, text="Login", width=18, command=self.login).pack(pady=15)
        tk.Label(root, text="Demo: admin / admin123", fg="gray").pack()

    def login(self):
        try:
            if authenticate(self.username.get(), self.password.get()):
                for widget in self.root.winfo_children():
                    widget.destroy()
                Dashboard(self.root)
            else:
                messagebox.showerror("Login failed", "Invalid username or password.")
        except Exception as exc:
            messagebox.showerror("Database error", str(exc))

def main():
    root = tk.Tk()
    root.title("Smart Institute Management System")
    try:
        ensure_demo_admin()
    except Exception as exc:
        messagebox.showerror("Database setup", f"{exc}\n\nRun database/schema.sql and check config.py.")
        root.destroy()
        return
    LoginWindow(root)
    root.mainloop()

if __name__ == "__main__":
    main()
