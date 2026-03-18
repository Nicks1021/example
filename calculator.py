import tkinter as tk

root = tk.Tk()
root.title("Simple Calculator")
root.geometry("320x400")
root.resizable(False, False)

entry = tk.Entry(root, font=("Arial", 20), bd=10, relief=tk.RIDGE, justify="right")
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

frame = tk.Frame(root)
frame.pack(expand=True, fill="both")

buttons = [
    ('7', '8', '9', '/'),
    ('4', '5', '6', '*'),
    ('1', '2', '3', '-'),
    ('0', '.', '=', '+')
]

for row in buttons:
    button_row = tk.Frame(frame)
    button_row.pack(expand=True, fill="both")
    for btn in row:
        if btn == "=":
            tk.Button(button_row, text=btn, font=("Arial", 18),
                      command=calculate).pack(side="left", expand=True, fill="both")
        else:
            tk.Button(button_row, text=btn, font=("Arial", 18),
                      command=lambda b=btn: click(b)).pack(side="left", expand=True, fill="both")

tk.Button(root, text="Clear", font=("Arial", 18), bg="red",
          command=clear).pack(fill="both", padx=10, pady=5)

root.mainloop()