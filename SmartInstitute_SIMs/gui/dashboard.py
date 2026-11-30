"""Tkinter dashboard and reusable CRUD window."""
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from services import ENTITY_CONFIG, list_records, add_record, edit_record, remove_record, attendance_percentage, fee_summary
from utilities.backup import create_backup

class Dashboard:
    def __init__(self, root):
        self.root = root
        root.title("SIMS - Admin Dashboard")
        root.geometry("1050x650")
        header = tk.Frame(root, bg="#243447", height=75)
        header.pack(fill="x")
        tk.Label(header, text="SMART INSTITUTE MANAGEMENT SYSTEM",
                 bg="#243447", fg="white", font=("Arial", 18, "bold")).pack(pady=20)
        body = tk.Frame(root, padx=20, pady=20)
        body.pack(fill="both", expand=True)
        tk.Label(body, text="Admin Dashboard", font=("Arial", 16, "bold")).pack(anchor="w", pady=(0,15))
        grid = tk.Frame(body)
        grid.pack(anchor="nw")
        for index, entity in enumerate(ENTITY_CONFIG):
            tk.Button(grid, text=entity, width=23, height=2,
                      command=lambda e=entity: CrudWindow(root, e)).grid(
                          row=index//3, column=index%3, padx=7, pady=7)
        bottom = tk.Frame(body)
        bottom.pack(anchor="w", pady=20)
        tk.Button(bottom, text="Student Summary", command=self.summary).pack(side="left", padx=5)
        tk.Button(bottom, text="Create Pickle Backup", command=self.backup).pack(side="left", padx=5)
        tk.Button(bottom, text="Logout", command=self.logout).pack(side="left", padx=5)

    def summary(self):
        sid = simpledialog.askstring("Student summary", "Enter Student ID:")
        if not sid:
            return
        try:
            percent = attendance_percentage(sid)
            total, paid, due = fee_summary(sid)
            messagebox.showinfo("Summary", f"Attendance: {percent}%\nTotal fee: {total:.2f}\nPaid: {paid:.2f}\nPending: {due:.2f}")
        except Exception as exc:
            messagebox.showerror("Error", str(exc))

    def backup(self):
        try:
            path = create_backup()
            messagebox.showinfo("Backup", f"Backup created:\n{path}")
        except Exception as exc:
            messagebox.showerror("Backup error", str(exc))

    def logout(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        from main_gui import LoginWindow
        LoginWindow(self.root)

class CrudWindow:
    def __init__(self, parent, entity):
        self.entity = entity
        self.cfg = ENTITY_CONFIG[entity]
        self.window = tk.Toplevel(parent)
        self.window.title(entity + " Management")
        self.window.geometry("1100x650")
        form = tk.LabelFrame(self.window, text="Record Details", padx=10, pady=10)
        form.pack(fill="x", padx=10, pady=10)
        self.entries = {}
        for i, (field, label) in enumerate(zip(self.cfg["fields"], self.cfg["labels"])):
            row, col = divmod(i, 3)
            tk.Label(form, text=label).grid(row=row*2, column=col, sticky="w", padx=5, pady=(3,0))
            entry = tk.Entry(form, width=30)
            entry.grid(row=row*2+1, column=col, padx=5, pady=(0,5), sticky="w")
            self.entries[field] = entry
        buttons = tk.Frame(self.window)
        buttons.pack(fill="x", padx=10)
        tk.Button(buttons, text="Add", command=self.add).pack(side="left", padx=4)
        tk.Button(buttons, text="Update selected", command=self.update).pack(side="left", padx=4)
        tk.Button(buttons, text="Delete selected", command=self.delete).pack(side="left", padx=4)
        tk.Button(buttons, text="Clear", command=self.clear).pack(side="left", padx=4)
        tk.Button(buttons, text="Refresh", command=self.refresh).pack(side="left", padx=4)
        table_frame = tk.Frame(self.window)
        table_frame.pack(fill="both", expand=True, padx=10, pady=10)
        self.tree = ttk.Treeview(table_frame, columns=self.cfg["columns"], show="headings")
        for col in self.cfg["columns"]:
            self.tree.heading(col, text=col.replace("_"," ").title())
            self.tree.column(col, width=125, anchor="center")
        yscroll = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        xscroll = ttk.Scrollbar(table_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=yscroll.set, xscrollcommand=xscroll.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        yscroll.grid(row=0, column=1, sticky="ns")
        xscroll.grid(row=1, column=0, sticky="ew")
        table_frame.rowconfigure(0, weight=1)
        table_frame.columnconfigure(0, weight=1)
        self.tree.bind("<<TreeviewSelect>>", self.select_record)
        self.refresh()

    def values(self):
        return [self.entries[field].get() for field in self.cfg["fields"]]

    def add(self):
        try:
            new_id = add_record(self.entity, self.values())
            messagebox.showinfo("Success", f"Record added. ID: {new_id}", parent=self.window)
            self.clear()
            self.refresh()
        except Exception as exc:
            messagebox.showerror("Add failed", str(exc), parent=self.window)

    def update(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Select record", "Select a row first.", parent=self.window)
            return
        record_id = self.tree.item(selected[0], "values")[0]
        try:
            count = edit_record(self.entity, record_id, self.values())
            messagebox.showinfo("Update", "Record updated." if count else "No changes made.", parent=self.window)
            self.refresh()
        except Exception as exc:
            messagebox.showerror("Update failed", str(exc), parent=self.window)

    def delete(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Select record", "Select a row first.", parent=self.window)
            return
        record_id = self.tree.item(selected[0], "values")[0]
        if not messagebox.askyesno("Confirm", f"Delete record ID {record_id}?", parent=self.window):
            return
        try:
            remove_record(self.entity, record_id)
            self.clear()
            self.refresh()
        except Exception as exc:
            messagebox.showerror("Delete failed", str(exc), parent=self.window)

    def clear(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

    def refresh(self):
        try:
            for item in self.tree.get_children():
                self.tree.delete(item)
            for row in list_records(self.entity):
                self.tree.insert("", tk.END, values=row)
        except Exception as exc:
            messagebox.showerror("Load failed", str(exc), parent=self.window)

    def select_record(self, _event=None):
        selected = self.tree.selection()
        if not selected:
            return
        values = self.tree.item(selected[0], "values")
        record = dict(zip(self.cfg["columns"], values))
        for field, entry in self.entries.items():
            entry.delete(0, tk.END)
            value = record.get(field, "")
            if value not in (None, "None"):
                entry.insert(0, value)
