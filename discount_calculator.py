import tkinter as tk
from tkinter import messagebox


def calculate_final_price() -> None:
    raw_price = entry_price.get().strip().replace(",", ".")
    raw_discount = entry_discount.get().strip().replace(",", ".")

    try:
        original_price = float(raw_price)
        discount_rate = float(raw_discount)
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers for the price and discount.")
        return

    if original_price < 0:
        messagebox.showerror("Invalid Input", "Original Price cannot be less than 0.")
        return

    if not (0 <= discount_rate <= 100):
        messagebox.showerror("Invalid Input", "Discount (%) must be between 0 and 100")
        return

    final_price = original_price - (original_price * (discount_rate / 100))
    result_label.config(text=f"Final Price: Rp {final_price:.2f}")


# Main Window
root = tk.Tk()
root.title("Discount Calculator")
root.geometry("360x240")
root.resizable(False, False)

# Original Price
tk.Label(root, text="Original Price:", font=("Arial", 10)).pack(pady=(18, 2))
entry_price = tk.Entry(root, font=("Arial", 11), width=20, justify="left")
entry_price.pack(pady=(0, 8))

# Discount (%)
tk.Label(root, text="Discount (%):", font=("Arial", 10)).pack(pady=(2, 2))
entry_discount = tk.Entry(root, font=("Arial", 11), width=20, justify="left")
entry_discount.pack(pady=(0, 12))

# Tombol Calculate
btn_calculate = tk.Button(
    root,
    text="Calculate",
    font=("Arial", 10),
    command=calculate_final_price,
)
btn_calculate.pack(pady=(0, 14))

# Label Hasil Final Price
result_label = tk.Label(root, text="Final Price: Rp 0.00", font=("Arial", 10))
result_label.pack()

root.mainloop() 