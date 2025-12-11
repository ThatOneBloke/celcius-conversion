from tkinter import *
window = Tk()
window.geometry("600x600")
window.title("Celcisu to Farenheight converter")

def conversion():
    Celcius = int(celciusentry.get())
    Farhenheight = Celcius * (9 / 5) + 32
    answer.config(text = "tempurature in fahrenheight is " + str(Farhenheight))

celciusentry = Entry(window)
celciusentry.place(x = 250, y = 300)

convertbutton = Button(window, text = "submit", bg = "purple", fg = "white", command = conversion)
convertbutton.place(x = 300, y = 350)

answer = Label(window)
answer.place(x = 100, y = 400)

window.mainloop()