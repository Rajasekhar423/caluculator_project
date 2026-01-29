import tkinter as tk

# ---------------- CONFIG ----------------
buttons = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "=",]
]

right_ops = ["÷", "×", "-", "+", "="]
top_ops = ["AC", "+/-", "%"]

bg_black = "#1C1C1C"
bg_gray = "#505050"
bg_light = "#D4D4D2"
bg_orange = "#FF9500"

A = None
operator = None

# ---------------- FUNCTIONS ----------------
def clear():
    global A, operator
    A = None
    operator = None
    display.config(text="0")

def calculate(op, a, b):
    if op == "+": return a + b
    if op == "-": return a - b
    if op == "×": return a * b
    if op == "÷": return a / b

def click(value):
    global A, operator

    if value in right_ops:
        if value == "=" and A is not None:
            b = float(display["text"])
            result = calculate(operator, A, b)
            display.config(text=int(result) if result.is_integer() else result)
            A = None
        else:
            A = float(display["text"])
            operator = value
            display.config(text="0")

    elif value in top_ops:
        if value == "AC":
            clear()
        elif value == "+/-":
            display.config(text=str(float(display["text"]) * -1))
        elif value == "%":
            display.config(text=str(float(display["text"]) / 100))

    else:
        if display["text"] == "0":
            display.config(text=value)
        else:
            display.config(text=display["text"] + value)

# ---------------- UI ----------------
root = tk.Tk()
root.title("Calculator")
root.resizable(False, False)

display = tk.Label(root, text="0", font=("Arial", 40),
                   bg=bg_black, fg="white", anchor="e", width=10)
display.grid(row=0, column=0, columnspan=4)

for r, row in enumerate(buttons, start=1):
    for c, val in enumerate(row):
        btn = tk.Button(root, text=val, font=("Arial", 24),
                        width=4, height=1,
                        command=lambda v=val: click(v))
        if val in top_ops:
            btn.config(bg=bg_light)
        elif val in right_ops:
            btn.config(bg=bg_orange, fg="white")
        else:
            btn.config(bg=bg_gray, fg="white")
        btn.grid(row=r, column=c)

root.mainloop()
