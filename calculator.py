import tkinter as tk

def click(event):
    text = event.widget.cget("text")

    if text == "=":
        try:
            result = eval(screen.get())
            screen_var.set(result)
        except:
            screen_var.set("Error")

    elif text == "C":
        screen_var.set("")

    else:
        screen_var.set(screen.get() + text)

root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.resizable(False, False)

screen_var = tk.StringVar()
screen = tk.Entry(root, textvar=screen_var, font="Arial 20", bd=10, relief=tk.RIDGE, justify=tk.RIGHT)
screen.pack(fill=tk.X, padx=10, pady=10)

btn_frame = tk.Frame(root)
btn_frame.pack()

buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "C", "0", "=", "+"
]

row = 0
col = 0

for btn in buttons:
    b = tk.Button(btn_frame, text=btn, font="Arial 14", width=5, height=2)
    b.grid(row=row, column=col, padx=5, pady=5)
    b.bind("<Button-1>", click)

    col += 1
    if col > 3:
        col = 0
        row += 1

root.mainloop()
