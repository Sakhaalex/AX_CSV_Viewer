import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import csv
import os

# ================================
# ROOT + STYLE
# ================================
root = tk.Tk()
root.title("AX CSV Viewer")
root.geometry("1300x720")
root.configure(bg="#f4f6f9")

style = ttk.Style()
style.theme_use("clam")

style.configure("TNotebook", background="#f4f6f9", borderwidth=0)
style.configure("TNotebook.Tab", font=("Segoe UI", 11, "bold"), padding=(14, 8))

style.configure("TLabelframe", background="#ffffff", padding=10)
style.configure("TLabelframe.Label", font=("Segoe UI", 11, "bold"), foreground="#2c3e50")

style.configure("TLabel", background="#ffffff", font=("Segoe UI", 10))
style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=10)

# ================================
# NOTEBOOK
# ================================
notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True)

# ================================
# CSV VIEWER TAB
# ================================
csv_tab = ttk.Frame(notebook)
notebook.add(csv_tab, text="CSV Viewer")

top_bar = ttk.LabelFrame(csv_tab, text="CSV Loader", padding=10)
top_bar.pack(fill="x", padx=15, pady=10)

table_frame = ttk.Frame(csv_tab)
table_frame.pack(fill="both", expand=True, padx=15, pady=10)

csv_path_var = tk.StringVar(value="No file selected")
use_header = tk.BooleanVar(value=True)

ttk.Label(top_bar, textvariable=csv_path_var, wraplength=800).pack(anchor="w")

ttk.Checkbutton(
    top_bar,
    text="First row contains headers",
    variable=use_header
).pack(anchor="w", pady=5)

# ================================
# TREEVIEW
# ================================
tree = ttk.Treeview(table_frame, show="headings")
vsb = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
hsb = ttk.Scrollbar(table_frame, orient="horizontal", command=tree.xview)

tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

tree.pack(side="top", fill="both", expand=True)
vsb.pack(side="right", fill="y")
hsb.pack(side="bottom", fill="x")

# ================================
# LOGIC
# ================================
def clear_table():
    tree.delete(*tree.get_children())
    tree["columns"] = ()

def load_csv():
    path = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
    if not path:
        return

    csv_path_var.set(path)
    clear_table()

    try:
        with open(path, newline="", encoding="utf-8") as f:
            rows = list(csv.reader(f))
    except Exception as e:
        messagebox.showerror("Error", str(e))
        return

    if not rows:
        messagebox.showerror("Error", "CSV file is empty")
        return

    if use_header.get():
        headers = rows[0]
        data = rows[1:]
    else:
        headers = [f"col_{i+1}" for i in range(len(rows[0]))]
        data = rows

    tree["columns"] = headers

    for h in headers:
        tree.heading(h, text=h)
        tree.column(h, width=150, anchor="w")

    for r in data:
        padded = r + [""] * (len(headers) - len(r))
        tree.insert("", "end", values=padded)

    root.title(f"AX CSV Viewer — {os.path.basename(path)}")

# ================================
# BUTTONS
# ================================
btn_bar = ttk.Frame(top_bar)
btn_bar.pack(anchor="w", pady=8)

ttk.Button(btn_bar, text="Load CSV", command=load_csv, width=18).pack(side="left", padx=5)
ttk.Button(btn_bar, text="Clear", command=clear_table, width=12).pack(side="left")

# ================================
# START
# ================================
root.mainloop()
