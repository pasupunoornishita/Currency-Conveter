from tkinter import Tk,ttk
from tkinter import *

from PIL import Image,ImageTk

#colors
cor0 = "#FFFFFF" # white
cor1 = "#333333" # black
cor2 = "#EB5D51" # red

window = Tk()
window.geometry('300x320')
window.title('converter')
window.configure(bg=cor0)
window.resizable(height = FALSE, width=FALSE)

#frames
top = Frame(window, width=300, height=60, bg=cor2)
top.grid(row=0,column=0)

main = Frame(window, width=300, height=260, bg=cor0)
main.grid(row=1,column=0)

#top frame

icon = Image.open('images/icon.png')
icon = icon.resize((40, 40))
icon = ImageTk.PhotoImage(icon)
app_name = Label(top, image = icon, compound=LEFT, text = "Currency Converter", hright=5, padx=13, pady=30, anchor=CENTER, font=('Arial 16 bold'), bg=cor2, fg=cor0)
app_name.place(x=0, y=0)


window.mainloop()