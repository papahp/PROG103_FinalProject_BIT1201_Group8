import tkinter as tk
from tkinter import messagebox, ttk, simpledialog
from PIL import Image, ImageTk

products = []

# =========================
# DASHBOARD APPLICATION
# =========================

class PharmacyApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Pharmacy Management System")
        self.root.geometry("1200x700")
        self.root.configure(bg="#F3F4F6")
        self.create_sidebar()
        self.content_frame = tk.Frame(self.root, bg="#F3F4F6")
        self.content_frame.pack(side="right", fill="both", expand=True)
        self.show_dashboard()

    def create_sidebar(self):
        self.sidebar = tk.Frame(self.root, bg="#111827", width=220)
        self.sidebar.pack(side="left", fill="y")

        tk.Label(
            self.sidebar, text="💊 PHARMACY",
            bg="#111827", fg="white",
            font=("Segoe UI", 16, "bold")
        ).pack(pady=30)

        for text, cmd in [
            ("Dashboard",  self.show_dashboard),
            ("Products",   self.show_products),
            ("Reports",    self.show_reports),
        ]:
            tk.Button(
                self.sidebar, text=text,
                bg="#1F2937", fg="white",
                font=("Segoe UI", 11), width=18,
                relief="flat", command=cmd
            ).pack(pady=10)

        tk.Button(
            self.sidebar, text="Logout",
            bg="#DC2626", fg="white",
            font=("Segoe UI", 11), width=18,
            relief="flat", command=self.root.destroy
        ).pack(pady=40)

    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def inventory_value(self):
        return sum(p["qty"] * p["price"] for p in products)

    # ─── DASHBOARD ────────────────────────────────────────────────
    def show_dashboard(self):
        self.clear_content()

        tk.Label(
            self.content_frame, text="Welcome, Admin 👋",
            bg="#F3F4F6", fg="#111827",
            font=("Segoe UI", 24, "bold")
        ).pack(pady=30)

        tk.Label(
            self.content_frame,
            text="Manage your pharmacy inventory efficiently.",
            bg="#F3F4F6", fg="#6B7280",
            font=("Segoe UI", 12)
        ).pack()

        cards = tk.Frame(self.content_frame, bg="#F3F4F6")
        cards.pack(pady=30)

        self._stat_card(cards, 0, "📦 Total Products", str(len(products)))
        self._stat_card(cards, 1, "💰 Inventory Value", f"Le {self.inventory_value():.2f}")

    def _stat_card(self, parent, col, label, value):
        card = tk.Frame(parent, bg="white", width=250, height=150)
        card.grid(row=0, column=col, padx=20)
        card.pack_propagate(False)
        tk.Label(card, text=label, bg="white", fg="#6B7280",
                 font=("Segoe UI", 12)).pack(pady=15)
        tk.Label(card, text=value, bg="white", fg="#14B8A6",
                 font=("Segoe UI", 28, "bold")).pack()

    # ─── PRODUCTS (Add form + live search table) ──────────────────
    def show_products(self):
        self.clear_content()

        tk.Label(
            self.content_frame, text="Products",
            bg="#F3F4F6", fg="#111827",
            font=("Segoe UI", 24, "bold")
        ).pack(pady=(20, 5))

        # ── Add-product form ──────────────────────────────────────
        form = tk.Frame(self.content_frame, bg="white", padx=30, pady=20)
        form.pack(fill="x", padx=20, pady=(0, 10))

        fields = tk.Frame(form, bg="white")
        fields.pack(side="left", fill="x", expand=True)

        tk.Label(fields, text="Product Name", bg="white",
                 font=("Segoe UI", 10)).grid(row=0, column=0, padx=10, sticky="w")
        tk.Label(fields, text="Quantity", bg="white",
                 font=("Segoe UI", 10)).grid(row=0, column=1, padx=10, sticky="w")
        tk.Label(fields, text="Unit Price (Le)", bg="white",
                 font=("Segoe UI", 10)).grid(row=0, column=2, padx=10, sticky="w")

        self.product_name = tk.Entry(fields, width=25, font=("Segoe UI", 11))
        self.product_name.grid(row=1, column=0, padx=10, ipady=4)

        self.quantity = tk.Entry(fields, width=12, font=("Segoe UI", 11))
        self.quantity.grid(row=1, column=1, padx=10, ipady=4)

        self.price = tk.Entry(fields, width=12, font=("Segoe UI", 11))
        self.price.grid(row=1, column=2, padx=10, ipady=4)

        tk.Button(
            form, text="＋ Add Product",
            bg="#14B8A6", fg="white",
            font=("Segoe UI", 11, "bold"),
            relief="flat", padx=14, pady=6,
            command=self._add_product_and_refresh
        ).pack(side="right", padx=10)

        # ── Search bar ────────────────────────────────────────────
        search_bar = tk.Frame(self.content_frame, bg="#F3F4F6")
        search_bar.pack(fill="x", padx=20, pady=(0, 6))

        tk.Label(
            search_bar, text="🔍", bg="#F3F4F6",
            font=("Segoe UI", 13)
        ).pack(side="left")

        self.search_var = tk.StringVar()
        self.search_var.trace("w", lambda *_: self._refresh_table())

        tk.Entry(
            search_bar, textvariable=self.search_var,
            width=35, font=("Segoe UI", 11)
        ).pack(side="left", ipady=4, padx=6)

        tk.Label(
            search_bar, text="Filter by:",
            bg="#F3F4F6", font=("Segoe UI", 10)
        ).pack(side="left", padx=(20, 4))

        self.filter_var = tk.StringVar(value="Name")
        ttk.Combobox(
            search_bar, textvariable=self.filter_var,
            values=["Name", "Qty (low→high)", "Qty (high→low)",
                    "Price (low→high)", "Price (high→low)"],
            state="readonly", width=16, font=("Segoe UI", 10)
        ).pack(side="left")
        self.filter_var.trace("w", lambda *_: self._refresh_table())

        # ── Product table ─────────────────────────────────────────
        table_frame = tk.Frame(self.content_frame, bg="white")
        table_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        cols = ("Product", "Quantity", "Price", "Value", "Actions")
        self.tree = ttk.Treeview(table_frame, columns=cols, show="headings")

        for col, w in zip(cols, (280, 110, 110, 130, 160)):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=w, anchor="center")
        self.tree.column("Product", anchor="w")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical",
                                  command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tree.pack(fill="both", expand=True)

        # Bind double-click for edit
        self.tree.bind("<Double-1>", self._on_double_click)

        # Row-level Edit / Delete via button overlay
        self.tree.bind("<<TreeviewSelect>>", self._on_row_select)

        self._refresh_table()

    def _add_product_and_refresh(self):
        try:
            name  = self.product_name.get().strip()
            qty   = int(self.quantity.get())
            price = float(self.price.get())
            if not name:
                raise ValueError("Name cannot be empty")
            products.append({"name": name, "qty": qty, "price": price})
            self.product_name.delete(0, tk.END)
            self.quantity.delete(0, tk.END)
            self.price.delete(0, tk.END)
            self._refresh_table()
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid input: {e}")

    def _get_filtered_products(self):
        query  = self.search_var.get().lower()
        sort   = self.filter_var.get()
        result = [p for p in products if query in p["name"].lower()]

        if sort == "Qty (low→high)":
            result.sort(key=lambda p: p["qty"])
        elif sort == "Qty (high→low)":
            result.sort(key=lambda p: p["qty"], reverse=True)
        elif sort == "Price (low→high)":
            result.sort(key=lambda p: p["price"])
        elif sort == "Price (high→low)":
            result.sort(key=lambda p: p["price"], reverse=True)
        else:
            result.sort(key=lambda p: p["name"].lower())

        return result

    def _refresh_table(self):
        if not hasattr(self, "tree"):
            return
        for row in self.tree.get_children():
            self.tree.delete(row)
        for p in self._get_filtered_products():
            idx  = products.index(p)
            val  = p["qty"] * p["price"]
            self.tree.insert(
                "", tk.END, iid=str(idx),
                values=(p["name"], p["qty"],
                        f"Le {p['price']:.2f}", f"Le {val:.2f}",
                        "✏️ Edit    🗑 Delete")
            )

    def _on_row_select(self, event):
        # handled via double-click and button logic
        pass

    def _on_double_click(self, event):
        region = self.tree.identify("column", event.x, event.y)
        item   = self.tree.focus()
        if not item:
            return
        col_index = int(region.replace("#", "")) - 1
        idx = int(item)

        if col_index == 4:          # Actions column
            # Determine which half was clicked (Edit left, Delete right)
            bbox = self.tree.bbox(item, column=region)
            if bbox:
                mid = bbox[0] + bbox[2] // 2
                if event.x < mid:
                    self._edit_product(idx)
                else:
                    self._delete_product(idx)
        else:
            self._edit_product(idx)

    def _edit_product(self, idx):
        p = products[idx]

        win = tk.Toplevel(self.root)
        win.title("Edit Product")
        win.geometry("360x280")
        win.configure(bg="white")
        win.grab_set()

        tk.Label(win, text="Edit Product", bg="white",
                 font=("Segoe UI", 16, "bold"), fg="#111827").pack(pady=15)

        frame = tk.Frame(win, bg="white", padx=30)
        frame.pack(fill="x")

        tk.Label(frame, text="Product Name", bg="white",
                 font=("Segoe UI", 10)).pack(anchor="w")
        name_e = tk.Entry(frame, width=30, font=("Segoe UI", 11))
        name_e.insert(0, p["name"])
        name_e.pack(pady=(2, 8), ipady=4)

        tk.Label(frame, text="Quantity", bg="white",
                 font=("Segoe UI", 10)).pack(anchor="w")
        qty_e = tk.Entry(frame, width=30, font=("Segoe UI", 11))
        qty_e.insert(0, str(p["qty"]))
        qty_e.pack(pady=(2, 8), ipady=4)

        tk.Label(frame, text="Unit Price (Le)", bg="white",
                 font=("Segoe UI", 10)).pack(anchor="w")
        price_e = tk.Entry(frame, width=30, font=("Segoe UI", 11))
        price_e.insert(0, str(p["price"]))
        price_e.pack(pady=(2, 8), ipady=4)

        def save():
            try:
                products[idx]["name"]  = name_e.get().strip()
                products[idx]["qty"]   = int(qty_e.get())
                products[idx]["price"] = float(price_e.get())
                win.destroy()
                self._refresh_table()
            except ValueError:
                messagebox.showerror("Error", "Invalid input", parent=win)

        tk.Button(
            win, text="Save Changes",
            bg="#14B8A6", fg="white",
            font=("Segoe UI", 11, "bold"),
            relief="flat", padx=12, pady=6,
            command=save
        ).pack(pady=10)

    def _delete_product(self, idx):
        name = products[idx]["name"]
        if messagebox.askyesno("Delete", f"Delete '{name}'?"):
            products.pop(idx)
            self._refresh_table()

    # ─── REPORTS ──────────────────────────────────────────────────
    def show_reports(self):
        self.clear_content()

        tk.Label(
            self.content_frame, text="Product Report",
            bg="#F3F4F6", fg="#111827",
            font=("Segoe UI", 24, "bold")
        ).pack(pady=20)

        table_frame = tk.Frame(self.content_frame, bg="white")
        table_frame.pack(fill="both", expand=True, padx=20, pady=20)

        cols = ("Product", "Quantity", "Price", "Value")
        tree = ttk.Treeview(table_frame, columns=cols, show="headings")

        for col, w in zip(cols, (250, 120, 120, 150)):
            tree.heading(col, text=col)
            tree.column(col, width=w, anchor="center")
        tree.column("Product", anchor="w")
        tree.pack(fill="both", expand=True)

        for p in products:
            val = p["qty"] * p["price"]
            tree.insert("", tk.END, values=(
                p["name"], p["qty"],
                f"Le {p['price']:.2f}", f"Le {val:.2f}"
            ))


# =========================
# LOGIN
# =========================

def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == "admin" and password == "1234":
        login_window.destroy()
        dashboard = tk.Tk()
        PharmacyApp(dashboard)
        dashboard.mainloop()
    else:
        messagebox.showerror("Login Failed", "Invalid Username or Password")


# =========================
# LOGIN WINDOW
# =========================

login_window = tk.Tk()
login_window.title("Pharmacy Login")
login_window.geometry("1200x700")
login_window.configure(bg="white")

left_frame = tk.Frame(login_window, bg="white")
left_frame.pack(side="left", fill="both")

try:
    img   = Image.open("pharmacy_login.png")
    img   = img.resize((600, 700))
    photo = ImageTk.PhotoImage(img)
    tk.Label(left_frame, image=photo, bg="white").pack()
except Exception:
    tk.Label(
        left_frame, text="💊",
        font=("Segoe UI", 120),
        bg="#14B8A6", fg="white", width=10
    ).pack(fill="both", expand=True)

right_frame = tk.Frame(login_window, bg="#F3F4F6", padx=60, pady=60)
right_frame.pack(side="right", fill="both", expand=True)

tk.Label(
    right_frame, text="💊 Pharmacy Management",
    font=("Segoe UI", 28, "bold"),
    bg="#F3F4F6", fg="#111827"
).pack(pady=(80, 10))

tk.Label(
    right_frame, text="Sign in to continue",
    font=("Segoe UI", 14),
    bg="#F3F4F6", fg="#6B7280"
).pack(pady=(0, 30))

tk.Label(right_frame, text="Username",
         font=("Segoe UI", 11), bg="#F3F4F6").pack(anchor="w")
username_entry = tk.Entry(right_frame, width=30, font=("Segoe UI", 12))
username_entry.pack(pady=(5, 20), ipady=6)

tk.Label(right_frame, text="Password",
         font=("Segoe UI", 11), bg="#F3F4F6").pack(anchor="w")
password_entry = tk.Entry(right_frame, width=30, show="*", font=("Segoe UI", 12))
password_entry.pack(pady=(5, 30), ipady=6)

tk.Button(
    right_frame, text="LOGIN",
    width=20, height=2,
    bg="#14B8A6", fg="white",
    font=("Segoe UI", 11, "bold"),
    relief="flat", command=login
).pack()

login_window.mainloop()