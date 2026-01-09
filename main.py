import tkinter as tk
from tkinter import ttk
from customer_service import add_customer, get_customers
from gold_api import get_gram_gold
from record_service import add_record, get_records_by_customer
from calculator import calculate_tl

# ================== ANA PENCERE ==================
root = tk.Tk()
root.title("Kuyumcu Müşteri & Altın Takip Sistemi")
root.geometry("900x550")
root.configure(bg="#f4f6f8")

style = ttk.Style()
style.theme_use("clam")

style.configure("TButton", font=("Segoe UI", 10), padding=6)
style.configure("TLabel", font=("Segoe UI", 10), background="#f4f6f8")
style.configure("Header.TLabel", font=("Segoe UI", 12, "bold"))

# ================== ALTIN FİYATI ==================
price_frame = tk.Frame(root, bg="#f4f6f8")
price_frame.pack(pady=10)

ttk.Label(price_frame, text="Gram Altın (TL):", style="Header.TLabel").pack(side="left", padx=5)

price_var = tk.StringVar()
api_price = get_gram_gold()
price_var.set(api_price if api_price else "")

price_entry = ttk.Entry(price_frame, textvariable=price_var, width=12)
price_entry.pack(side="left")

# ================== ANA ALAN ==================
main_frame = tk.Frame(root, bg="#f4f6f8")
main_frame.pack(pady=10, fill="both", expand=True)

# ================== MÜŞTERİ LİSTESİ ==================
left_frame = tk.Frame(main_frame, bg="#ffffff", bd=1, relief="solid")
left_frame.pack(side="left", padx=10, pady=5, fill="y")

ttk.Label(left_frame, text="Müşteriler", style="Header.TLabel").pack(pady=5)

listbox = tk.Listbox(left_frame, width=30, height=22, font=("Segoe UI", 10))
listbox.pack(padx=10, pady=5)

def refresh_customers():
    listbox.delete(0, tk.END)
    for c in get_customers():
        listbox.insert(tk.END, f"{c[0]} - {c[1]}")

refresh_customers()

# ================== SAĞ PANEL ==================
right = tk.Frame(main_frame, bg="#ffffff", bd=1, relief="solid")
right.pack(side="right", padx=10, pady=5, fill="both", expand=True)

ttk.Label(right, text="Müşteri Ekle", style="Header.TLabel").pack(pady=5)

name_entry = ttk.Entry(right)
name_entry.pack(pady=3)

phone_entry = ttk.Entry(right)
phone_entry.pack(pady=3)

def save_customer():
    if not name_entry.get().strip():
        return
    add_customer(name_entry.get(), phone_entry.get(), "")
    refresh_customers()
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)

ttk.Button(right, text="Müşteri Ekle", command=save_customer).pack(pady=5)

ttk.Separator(right, orient="horizontal").pack(fill="x", pady=10)

ttk.Label(right, text="Kayıt Ekle", style="Header.TLabel").pack(pady=5)

record_type_var = tk.StringVar(value="borç")
ttk.Radiobutton(right, text="Borç", variable=record_type_var, value="borç").pack(anchor="w")
ttk.Radiobutton(right, text="Emanet", variable=record_type_var, value="emanet").pack(anchor="w")

gold_type_entry = ttk.Entry(right)
gold_type_entry.pack(pady=3)
gold_type_entry.insert(0, "22 / 24")

amount_entry = ttk.Entry(right)
amount_entry.pack(pady=3)
amount_entry.insert(0, "Gram")

note_entry = ttk.Entry(right)
note_entry.pack(pady=3)
note_entry.insert(0, "Not")

result_label = ttk.Label(right, text="")
result_label.pack(pady=5)

summary_label = ttk.Label(right, text="", foreground="blue")
summary_label.pack(pady=5)

def update_summary():
    selection = listbox.curselection()
    if not selection:
        return

    customer_id = int(listbox.get(selection[0]).split(" - ")[0])
    gram_price = float(price_entry.get())

    records = get_records_by_customer(customer_id)

    total_borc = total_emanet = 0
    for record_type, gold_type, amount, _ in records:
        tl = calculate_tl(gold_type, amount, gram_price)
        if record_type == "borç":
            total_borc += tl
        else:
            total_emanet += tl

    summary_label.config(
        text=f"Toplam Borç: {total_borc:.2f} ₺ | Toplam Emanet: {total_emanet:.2f} ₺"
    )

def save_record():
    selection = listbox.curselection()
    if not selection:
        return

    customer_id = int(listbox.get(selection[0]).split(" - ")[0])
    gram_price = float(price_entry.get())

    add_record(
        customer_id,
        record_type_var.get(),
        gold_type_entry.get(),
        float(amount_entry.get()),
        note_entry.get()
    )

    tl = calculate_tl(gold_type_entry.get(), float(amount_entry.get()), gram_price)
    result_label.config(text=f"TL Karşılığı: {tl:.2f} ₺")

    update_summary()

ttk.Button(right, text="Kaydı Ekle", command=save_record).pack(pady=5)

listbox.bind("<<ListboxSelect>>", lambda e: update_summary())

root.mainloop()
