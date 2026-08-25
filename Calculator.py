import tkinter as tk


# =========================
# FUNCTION OPERASI
# =========================

def add(x, y):
    return x + y


def substract(x, y):
    return x - y


def multiply(x, y):
    return x * y


def divide(x, y):
    if y == 0:
        return "Tidak bisa dibagi 0"
    return x / y


def modulus(x, y):
    if y == 0:
        return "Tidak bisa modulus dengan 0"
    return x % y


# =========================
# FUNCTION CALCULATOR
# =========================

def calculate(operation):
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())

        if operation == "+":
            result = add(num1, num2)

        elif operation == "-":
            result = substract(num1, num2)

        elif operation == "×":
            result = multiply(num1, num2)

        elif operation == "÷":
            result = divide(num1, num2)

        elif operation == "%":
            result = modulus(num1, num2)

        result_label.config(
            text=f"Hasil\n{num1:g} {operation} {num2:g} = {result}"
        )

    except ValueError:
        result_label.config(
            text="Masukkan angka yang valid!"
        )


def clear():
    entry_num1.delete(0, tk.END)
    entry_num2.delete(0, tk.END)
    result_label.config(text="Hasil\n-")


# =========================
# WINDOW
# =========================

root = tk.Tk()

root.title("Python Calculator")
root.geometry("420x520")
root.resizable(False, False)


# =========================
# TITLE
# =========================

title = tk.Label(
    root,
    text="CALCULATOR SIMPLE",
    font=("Arial", 24, "bold")
)

title.pack(pady=20)


subtitle = tk.Label(
    root,
    text="Simple Python Calculator",
    font=("Arial", 10)
)

subtitle.pack()


# =========================
# INPUT ANGKA
# =========================

input_frame = tk.Frame(root)
input_frame.pack(pady=25)


tk.Label(
    input_frame,
    text="Angka Pertama",
    font=("Arial", 11)
).grid(row=0, column=0, padx=10, pady=5)

entry_num1 = tk.Entry(
    input_frame,
    width=15,
    font=("Arial", 14),
    justify="center"
)

entry_num1.grid(row=1, column=0, padx=10)


tk.Label(
    input_frame,
    text="Angka Kedua",
    font=("Arial", 11)
).grid(row=0, column=1, padx=10, pady=5)

entry_num2 = tk.Entry(
    input_frame,
    width=15,
    font=("Arial", 14),
    justify="center"
)

entry_num2.grid(row=1, column=1, padx=10)


# =========================
# OPERASI
# =========================

operation_label = tk.Label(
    root,
    text="Pilih Operasi",
    font=("Arial", 13, "bold")
)

operation_label.pack(pady=10)


button_frame = tk.Frame(root)
button_frame.pack()


operations = [
    ("+", "+"),
    ("−", "-"),
    ("×", "×"),
    ("÷", "÷"),
    ("%", "%")
]


for i, (display, operation) in enumerate(operations):

    button = tk.Button(
        button_frame,
        text=display,
        font=("Arial", 18, "bold"),
        width=5,
        height=2,
        command=lambda op=operation: calculate(op)
    )

    button.grid(
        row=i // 3,
        column=i % 3,
        padx=5,
        pady=5
    )


# =========================
# HASIL
# =========================

result_label = tk.Label(
    root,
    text="Hasil\n-",
    font=("Arial", 15, "bold")
)

result_label.pack(pady=25)


# =========================
# CLEAR BUTTON
# =========================

clear_button = tk.Button(
    root,
    text="CLEAR",
    font=("Arial", 11, "bold"),
    width=15,
    command=clear
)

clear_button.pack()


# =========================
# EXIT BUTTON
# =========================

exit_button = tk.Button(
    root,
    text="KELUAR",
    font=("Arial", 11, "bold"),
    width=15,
    command=root.destroy
)

exit_button.pack(pady=10)


# =========================
# RUN PROGRAM
# =========================

root.mainloop()