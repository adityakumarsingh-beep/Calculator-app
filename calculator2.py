import tkinter as tk

# Button click function
def click(event):
    text = event.widget.cget("text")

    if text == "=":
        try:
            result = str(eval(screen.get()))
            screen.set(result)
        except:
            screen.set("Error")

    elif text == "C":
        screen.set("")

    elif text == "DEL":
        screen.set(screen.get()[:-1])

    else:
        screen.set(screen.get() + text)

# Keyboard support
def key_press(event):
    key = event.char

    if key in "0123456789+-*/.":
        screen.set(screen.get() + key)

    elif event.keysym == "Return":
        try:
            result = str(eval(screen.get()))
            screen.set(result)
        except:
            screen.set("Error")

    elif event.keysym == "BackSpace":
        screen.set(screen.get()[:-1])

# Main window
root = tk.Tk()
root.title("My Calculator 🔥")
root.geometry("300x400")

# Display
screen = tk.StringVar()
entry = tk.Entry(root, textvar=screen, font="Arial 20", bg="black", fg="white", justify="right")
entry.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=15)

# Buttons
buttons = [
    ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3),
    ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3),
    ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3),
    ("0",4,0), (".",4,1), ("=",4,2), ("+",4,3),
    ("C",5,0), ("DEL",5,1)
]

# Create buttons
for (text, row, col) in buttons:
    b = tk.Button(root, text=text, font="Arial 15", width=5, height=2, bg="gray", fg="white")
    b.grid(row=row, column=col, padx=5, pady=5)
    b.bind("<Button-1>", click)

# Keyboard bind
root.bind("<Key>", key_press)

# Run app
root.mainloop()
