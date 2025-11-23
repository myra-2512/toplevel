from tkinter import *

root=Tk()
root.geometry("400x400")
root.title("main")

def topwin():
    top=Toplevel()
    top.geometry("180x180")
    top.title("top window")
    lbl=Label(top,text="this is top window")
    lbl.pack()
    top.mainloop()

l=Label(root,text="This is a main window")
btn=Button(root,text="Click here to open top window",command=topwin)
l.pack()
btn.pack()
root.mainloop() 