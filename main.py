import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

products = []

# ---------------- LOGIN FUNCTION ----------------

def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == "admin" and password == "1234":
        login_window.destroy()
        open_stock_system()
    else:
        messagebox.showerror("Login Failed", "Invalid Username or Password")


# ---------------- STOCK SYSTEM ----------------

def open_stock_system():

    def add_product():
        product = product_entry.get()
        quantity = quantity_entry.get()
        price = price_entry.get()

        if product == "" or quantity == "" or price == "":
            messagebox.showerror("Error", "Please fill all fields")
            return

        total = int(quantity) * float(price)

        products.append(
            f"{product} | Qty: {quantity} | Price: {price} | Value: {total}"
        )

        result_label.config(text=f"✅ {product} added successfully")

    def view_products():

        report_window = tk.Toplevel()
        report_window.title("Product Report")
        report_window.geometry("600x400")
        report_window.configure(bg="white")

        title = tk.Label(
            report_window,
            text="📋 Product Report",
            font=("Arial", 18, "bold"),
            bg="white",
            fg="#00695C"
        )
        title.pack(pady=10)

        report_text = tk.Text(
            report_window,
            width=70,
            height=15
        )
        report_text.pack(pady=10)

        if len(products) == 0:
            report_text.insert(tk.END, "No products available")
        else:
            for item in products:
                report_text.insert(tk.END, item + "\n")

            report_text.insert(
                tk.END,
                f"\n\nTotal Products: {len(products)}"
            )

        report_text.config(state="disabled")

    def clear_fields():
        product_entry.delete(0, tk.END)
        quantity_entry.delete(0, tk.END)
        price_entry.delete(0, tk.END)

    def clear_products():
        products.clear()
        result_label.config(text="🗑 Product list cleared")

    def exit_program():
        window.destroy()

    # Main Window
    window = tk.Tk()
    window.title("Pharmacy Stock Management System")
    window.geometry("800x600")
    window.configure(bg="#EAF6F6")

    # Title
    title = tk.Label(
        window,
        text="💊 Pharmacy Stock Management System",
        font=("Arial", 20, "bold"),
        bg="#EAF6F6",
        fg="#00695C"
    )
    title.pack(pady=20)

    # Frame
    frame = tk.Frame(window, bg="white", padx=20, pady=20)
    frame.pack(pady=10)

    tk.Label(
        frame,
        text="Product Name",
        bg="white",
        font=("Arial", 11, "bold")
    ).pack()

    product_entry = tk.Entry(frame, width=35)
    product_entry.pack(pady=5)

    tk.Label(
        frame,
        text="Quantity",
        bg="white",
        font=("Arial", 11, "bold")
    ).pack()

    quantity_entry = tk.Entry(frame, width=35)
    quantity_entry.pack(pady=5)

    tk.Label(
        frame,
        text="Unit Price",
        bg="white",
        font=("Arial", 11, "bold")
    ).pack()

    price_entry = tk.Entry(frame, width=35)
    price_entry.pack(pady=5)

    tk.Button(
        frame,
        text="Add Product",
        width=20,
        bg="#26A69A",
        fg="white",
        command=add_product
    ).pack(pady=5)

    tk.Button(
        frame,
        text="View Products",
        width=20,
        bg="#0288D1",
        fg="white",
        command=view_products
    ).pack(pady=5)

    tk.Button(
        frame,
        text="Clear",
        width=20,
        bg="#FB8C00",
        fg="white",
        command=clear_fields
    ).pack(pady=5)

    tk.Button(
        frame,
        text="Clear Product List",
        width=20,
        bg="#8E24AA",
        fg="white",
        command=clear_products
    ).pack(pady=5)

    tk.Button(
        frame,
        text="Exit",
        width=20,
        bg="#E53935",
        fg="white",
        command=exit_program
    ).pack(pady=5)

    result_label = tk.Label(
        window,
        text="",
        bg="#EAF6F6",
        fg="#333333",
        font=("Arial", 11)
    )
    result_label.pack(pady=20)

    window.mainloop()


# ---------------- LOGIN WINDOW ----------------

login_window = tk.Tk()
login_window.title("Pharmacy Login")
login_window.geometry("1000x550")
login_window.configure(bg="white")

# LEFT IMAGE

left_frame = tk.Frame(login_window, bg="white")
left_frame.pack(side="left", fill="both")

img = Image.open("pharmacy_login.png")
img = img.resize((500, 550))

photo = ImageTk.PhotoImage(img)

image_label = tk.Label(
    left_frame,
    image=photo,
    bg="white"
)
image_label.image = photo
image_label.pack()

card = tk.Frame(
    login_window,
    bg="white",
    padx=40,
    pady=40

)
card.pack(
    side="right",
    expand=True,
    pady=50
)

title = tk.Label(
    card,
    text="💊 Pharmacy Login",
    font=("Arial", 18, "bold"),
    bg="white",
    fg="#00695C"
)
title.pack(pady=10)

tk.Label(
    card,
    text="Username",
    bg="white",
    font=("Arial", 11)
).pack()

username_entry = tk.Entry(card, width=30)
username_entry.pack(pady=5)

tk.Label(
    card,
    text="Password",
    bg="white",
    font=("Arial", 11)
).pack()

password_entry = tk.Entry(card, width=30, show="*")
password_entry.pack(pady=5)

tk.Button(
    card,
    text="Login",
    width=25,
    bg="#26A69A",
    fg="white",
    command=login
).pack(pady=15)

login_window.mainloop()