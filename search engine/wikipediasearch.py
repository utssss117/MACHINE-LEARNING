from tkinter import *
import wikipedia
from tkinter import font
from PIL import Image, ImageTk


def get_data():
    entry_value = entry.get()
    answer.delete(1.0, END)
    try:
        answer_value = wikipedia.summary(entry_value)
        answer.insert(INSERT, answer_value)
    except:
        answer.insert(INSERT, "ERROR! Invalid input or poor internet connection")


win = Tk()
win.title("Wikipedia Search")
win.geometry("600x500")


# Load and set background image FIRST, before any other widgets
try:
    bg_image = Image.open("background.png")
    bg_image = bg_image.resize((600, 500), Image.LANCZOS)
    bg_photo = ImageTk.PhotoImage(bg_image)
    win.bg_photo = bg_photo  # Keep a reference to prevent garbage collection
    bg_label = Label(win, image=win.bg_photo)
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
    bg_label.lower()  # Ensure the background is at the very back
except Exception as e:
    print("Background image not found or error loading image:", e)


# Custom fonts
title_font = font.Font(family="Helvetica", size=20, weight="bold")
entry_font = font.Font(family="Segoe UI", size=12)
button_font = font.Font(family="Segoe UI", size=12, weight="bold")
text_font = font.Font(family="Segoe UI", size=11)



topframe = Frame(win, highlightthickness=0, bd=0)
topframe.pack(side=TOP, fill=X, pady=(10,0))
title_label = Label(topframe, text="Wikipedia Search", font=title_font, fg="#6a4c93", pady=10)
title_label.pack()
entry = Entry(topframe, font=entry_font, bg="#f2e9e4", fg="#1a1a1a", bd=2, relief=GROOVE, insertbackground="#1a1a1a", width=12)
entry.pack(pady=10, padx=10)
button = Button(topframe, text="Search", command=get_data, font=("Segoe UI", 18, "bold"), bg="#ffb703", fg="#22223b", activebackground="#fb8500", activeforeground="#fff", bd=3, relief=RAISED, padx=30, pady=10, cursor="hand2")
button.pack(pady=(0,16))



bottomframe = Frame(win, highlightthickness=0, bd=0)
bottomframe.place(relx=0.5, rely=0.18, anchor='n', relwidth=0.95, relheight=0.78)
scroll = Scrollbar(bottomframe)
scroll.pack(side=RIGHT, fill=Y)
answer = Text(
    bottomframe,
    width=60,
    height=20,
    yscrollcommand=scroll.set,
    wrap=WORD,
    font=text_font,
    bg="#f2e9e4",
    fg="#22223b",
    bd=2,
    relief=GROOVE,
    padx=10,
    pady=10,
    insertbackground="#22223b"
)
scroll.config(command=answer.yview)
answer.pack(padx=10, pady=10)

# Add some padding to the window
win.grid_rowconfigure(1, weight=1)
win.grid_columnconfigure(0, weight=1)

win.mainloop()