#
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title("Denomination Calculator")
root.configure(bg="lightblue")
root.geometry("650x650")


upload = Image.open("app_img.jpg")
upload = upload.resize((300, 300))
img = ImageTk.PhotoImage(upload)

lbl = Label(root, image=img, bg="lightblue")
lbl.place(x=180, y=180)

lbl1 = Label(
    root,
    text="Hey user! Welcome to Denomination Calculator",
    bg="lightblue",
)
lbl1.place(relx=0.5, y=350, anchor=CENTER)


def msg():
    
    answer = messagebox.askyesno(
        "Alert", "Do you want to calculate the denomination count?"
    )
    if answer:
        topwin()


btn1 = Button(
    root,
    text="Let's get started",
    command=msg,
    bg="brown",
    fg="white"
)
btn1.place(x=260, y=360)


def topwin():
    top = Toplevel()
    top.title("Denomination Calculator")
    top.configure(bg="light grey")
    top.geometry("600x350+50+50")

    lbl2 = Label(
        top,
        text="Here are the number of notes for each denomination",
        bg="light grey"
    )
    l1 = Label(top, text="2000", bg="light grey")
    l2 = Label(top, text="500", bg="light grey")
    l3 = Label(top, text="100", bg="light grey")

    
    amount_label = Label(top, text="Enter amount:", bg="light grey")
    amount_entry = Entry(top)

    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)

    def calculator():
        try:
            raw = amount_entry.get().strip()
            if raw == "":
                raise ValueError("Empty input")
            amount = int(raw)
            if amount < 0:
                raise ValueError("Amount must be non-negative")
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid non-negative integer amount")
            return

        
        remaining = amount
        note2000 = remaining // 2000
        remaining = remaining % 2000
        note500 = remaining // 500
        remaining = remaining % 500
        note100 = remaining // 100

        
        t1.delete(0, END)
        t2.delete(0, END)
        t3.delete(0, END)

        t1.insert(END, str(note2000))
        t2.insert(END, str(note500))
        t3.insert(END, str(note100))

    calc_btn = Button(top, text="Calculate", command=calculator, bg="brown", fg="white")

    lbl2.place(x=130, y=20)
    l1.place(x=100, y=100)
    l2.place(x=220, y=100)
    l3.place(x=340, y=100)

    amount_label.place(x=100, y=60)
    amount_entry.place(x=200, y=60)

    t1.place(x=100, y=120)
    t2.place(x=220, y=120)
    t3.place(x=340, y=120)

    calc_btn.place(x=260, y=250)

    
root.mainloop()