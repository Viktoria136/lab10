import math
import tkinter as tk
from tkinter import messagebox
def series_sum(x):
    if x + 0.1 <= 0:
        raise ValueError("Має виконуватися x + 0,1 > 0")
    s = 0.0
    for k in range(1, 13):
        s += (math.sin(k * x) + k) / ((x + 0.1) ** (1 / k) + 6 * k)
    return s
def calculate(event=None):
    try:
        x = float(entry_x.get().replace(",", "."))
        s = series_sum(x)
        label_result.config(text=f"Сума = {s:.4f}")
    except ValueError as e:
        if "could not convert" in str(e):
            messagebox.showerror("Помилка", "Введіть коректне число x!")
        else:
            messagebox.showerror("Помилка", str(e))
root = tk.Tk()
root.title("Проєкт «Сума»")
root.geometry("420x200")
tk.Label(root, text="S = Σ (k=1..12) (sin(kx) + k) / ( (x+0,1)^(1/k) + 6k )").grid(
    row=0, column=0, columnspan=2, padx=10, pady=10)
tk.Label(root, text="Введіть x:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
entry_x = tk.Entry(root)
entry_x.grid(row=1, column=1, padx=10, pady=5)
entry_x.insert(0, "1")
entry_x.focus()
button = tk.Button(root, text="Обчислити")
button.grid(row=2, column=0, columnspan=2, padx=10, pady=10)
button.bind("<Button-1>", calculate)
root.bind("<Return>", calculate)
label_result = tk.Label(root, text="Результат:")
label_result.grid(row=3, column=0, columnspan=2, padx=10, pady=5)
root.mainloop()