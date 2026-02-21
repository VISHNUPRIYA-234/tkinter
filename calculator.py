import tkinter as tk
import math

root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("420x600")
root.minsize(420, 600)

# Configure grid (important for full page)
root.rowconfigure(0, weight=1)
root.rowconfigure(1, weight=6)
root.columnconfigure(0, weight=1)

# ================= DISPLAY =================
display = tk.Entry(
    root,
    font=("Arial " , 24),
    borderwidth=4,
    relief="ridge",
    justify="right"
)
display.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

# ================= FUNCTIONS =================
def insert(val):
    display.insert(tk.END, val)

def clear():
    display.delete(0, tk.END)

def backspace():
    display.delete(len(display.get()) - 1)

def calculate():
    try:
        result = eval(display.get())
        clear()
        display.insert(0, result)
    except:
        clear()
        display.insert(0, "Error")

def sin(): insert("math.sin(")
def cos(): insert("math.cos(")
def tan(): insert("math.tan(")
def log(): insert("math.log10(")
def ln(): insert("math.log(")
def sqrt(): insert("math.sqrt(")
def pi(): insert("math.pi")
def e(): insert("math.e")

# ================= BUTTON FRAME =================
frame = tk.Frame(root)
frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

# Grid config for buttons
for i in range(8):
    frame.rowconfigure(i, weight=1)
for j in range(4):
    frame.columnconfigure(j, weight=1)

# ================= BUTTONS =================
buttons = [
    ("sin", sin), ("cos", cos), ("tan", tan), ("√", sqrt),
    ("log", log), ("ln", ln), ("π", pi), ("e", e),
    ("(", lambda: insert("(")), (")", lambda: insert(")")), ("^", lambda: insert("**")), ("⌫", backspace),
    ("7", lambda: insert("7")), ("8", lambda: insert("8")), ("9", lambda: insert("9")), ("/", lambda: insert("/")),
    ("4", lambda: insert("4")), ("5", lambda: insert("5")), ("6", lambda: insert("6")), ("*", lambda: insert("*")),
    ("1", lambda: insert("1")), ("2", lambda: insert("2")), ("3", lambda: insert("3")), ("-", lambda: insert("-")),
    ("0", lambda: insert("0")), (".", lambda: insert(".")), ("C", clear), ("+", lambda: insert("+")),
]

r = 0
c = 0
for text, cmd in buttons:
    tk.Button(
        frame,
        text=text,
        font=("Arial", 16),
        command=cmd
    ).grid(row=r, column=c, sticky="nsew", padx=5, pady=5)

    c += 1
    if c == 4:
        c = 0
        r += 1

# ================= EQUAL BUTTON =================
tk.Button(
    root,
    text="=",
    font=("Arial", 20),
    bg="lightgreen",
    command=calculate
).grid(row=2, column=0, sticky="nsew", padx=10, pady=10)

root.rowconfigure(2, weight=1)

root.mainloop()