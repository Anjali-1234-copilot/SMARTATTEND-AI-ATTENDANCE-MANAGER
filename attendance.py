import tkinter as tk
from tkinter import *
import os, cv2
import shutil
import csv
import numpy as np
from PIL import ImageTk, Image
import pandas as pd
import datetime
import time
import tkinter.font as font
import pyttsx3

# project module
import show_attendance
import takeImage
import trainImage
import automaticAttedance

# engine = pyttsx3.init()
# engine.say("Welcome!")
# engine.say("Please browse through your options..")
# engine.runAndWait()


def text_to_speech(user_text):
    engine = pyttsx3.init()
    engine.say(user_text)
    engine.runAndWait()


haarcasecade_path = "haarcascade_frontalface_default.xml"
trainimagelabel_path = (
    "./TrainingImageLabel/Trainner.yml"
)
trainimage_path = "/TrainingImage"
if not os.path.exists(trainimage_path):
    os.makedirs(trainimage_path)

studentdetail_path = (
    "./StudentDetails/studentdetails.csv"
)
attendance_path = "Attendance"

window = Tk()
window.title("SmartAttend - AI Attendance System")
window.geometry("1280x720")
dialog_title = "EXIT"
dialog_text = "Are you sure you want to exit SmartAttend?"
window.configure(background="#0f172a")  # Modern dark blue theme
window.iconbitmap("AMS.ico") if os.path.exists("AMS.ico") else None


# to destroy screen
def del_sc1():
    sc1.destroy()


# error message for name and no
def err_screen():
    global sc1
    sc1 = tk.Tk()
    sc1.geometry("400x110")
    sc1.iconbitmap("AMS.ico")
    sc1.title("Warning!!")
    sc1.configure(background="#1c1c1c")
    sc1.resizable(0, 0)
    tk.Label(
        sc1,
        text="Enrollment & Name required!!!",
        fg="yellow",
        bg="#1c1c1c",  # Dark background for the error window
        font=("Verdana", 16, "bold"),
    ).pack()
    tk.Button(
        sc1,
        text="OK",
        command=del_sc1,
        fg="yellow",
        bg="#333333",  # Darker button color
        width=9,
        height=1,
        activebackground="red",
        font=("Verdana", 16, "bold"),
    ).place(x=110, y=50)

def testVal(inStr, acttyp):
    if acttyp == "1":  # insert
        if not inStr.isdigit():
            return False
    return True


logo = Image.open("UI_Image/0001.png")
logo = logo.resize((50, 47), Image.LANCZOS)
logo1 = ImageTk.PhotoImage(logo)
titl = tk.Label(window, bg="#0f172a", relief=RIDGE, bd=10, font=("Verdana", 30, "bold"))
titl.pack(fill=X)
l1 = tk.Label(window, image=logo1, bg="#0f172a",)
l1.place(x=470, y=10)


titl = tk.Label(
    window, text="SmartAttend", bg="#0f172a", fg="#3b82f6", font=("Verdana", 27, "bold"),
)
titl.place(x=525, y=12)

a = tk.Label(
    window,
    text="AI-Powered Attendance System",
    bg="#0f172a",  # Modern dark background
    fg="#60a5fa",  # Modern blue text color
    bd=10,
    font=("Verdana", 35, "bold"),
)
a.pack()


ri = Image.open("UI_Image/register.png")
r = ImageTk.PhotoImage(ri)
label1 = Label(window, image=r)
label1.image = r
label1.place(x=100, y=270)

ai = Image.open("UI_Image/attendance.png")
a = ImageTk.PhotoImage(ai)
label2 = Label(window, image=a)
label2.image = a
label2.place(x=980, y=270)

vi = Image.open("UI_Image/verifyy.png")
v = ImageTk.PhotoImage(vi)
label3 = Label(window, image=v)
label3.image = v
label3.place(x=600, y=270)


def TakeImageUI():
    ImageUI = Tk()
    ImageUI.title("SmartAttend - Student Registration")
    ImageUI.geometry("780x480")
    ImageUI.configure(background="#0f172a")  # Modern dark background
    ImageUI.resizable(0, 0)
    titl = tk.Label(ImageUI, bg="#0f172a", relief=RIDGE, bd=10, font=("Verdana", 30, "bold"))
    titl.pack(fill=X)
    # image and title
    titl = tk.Label(
        ImageUI, text="Register Your Face", bg="#0f172a", fg="#10b981", font=("Verdana", 30, "bold"),
    )
    titl.place(x=220, y=12)

    # heading
    a = tk.Label(
        ImageUI,
        text="Enter Student Details",
        bg="#0f172a",  # Modern dark background
        fg="#60a5fa",  # Modern blue text color
        bd=10,
        font=("Verdana", 24, "bold"),
    )
    a.place(x=230, y=75)

    # ER no
    lbl1 = tk.Label(
        ImageUI,
        text="Enrollment No",
        width=10,
        height=2,
        bg="#0f172a",
        fg="#60a5fa",
        bd=5,
        relief=RIDGE,
        font=("Verdana", 14),
    )
    lbl1.place(x=120, y=130)
    txt1 = tk.Entry(
        ImageUI,
        width=17,
        bd=5,
        validate="key",
        bg="#1e293b",  # Modern dark input background
        fg="#e2e8f0",  # Light text color for input
        relief=RIDGE,
        font=("Verdana", 18, "bold"),
    )
    txt1.place(x=250, y=130)
    txt1["validatecommand"] = (txt1.register(testVal), "%P", "%d")

    # name
    lbl2 = tk.Label(
        ImageUI,
        text="Name",
        width=10,
        height=2,
        bg="#0f172a",
        fg="#60a5fa",
        bd=5,
        relief=RIDGE,
        font=("Verdana", 14),
    )
    lbl2.place(x=120, y=200)
    txt2 = tk.Entry(
        ImageUI,
        width=17,
        bd=5,
        bg="#1e293b",  # Modern dark input background
        fg="#e2e8f0",  # Light text color for input
        relief=RIDGE,
        font=("Verdana", 18, "bold"),
    )
    txt2.place(x=250, y=200)

    lbl3 = tk.Label(
        ImageUI,
        text="Status",
        width=10,
        height=2,
        bg="#0f172a",
        fg="#60a5fa",
        bd=5,
        relief=RIDGE,
        font=("Verdana", 14),
    )
    lbl3.place(x=120, y=270)

    message = tk.Label(
        ImageUI,
        text="Ready to capture images",
        width=32,
        height=2,
        bd=5,
        bg="#1e293b",  # Modern dark background for messages
        fg="#10b981",  # Green text color for messages
        relief=RIDGE,
        font=("Verdana", 14, "bold"),
    )
    message.place(x=250, y=270)

    def take_image():
        l1 = txt1.get()
        l2 = txt2.get()
        takeImage.TakeImage(
            l1,
            l2,
            haarcasecade_path,
            trainimage_path,
            message,
            err_screen,
            text_to_speech,
        )
        txt1.delete(0, "end")
        txt2.delete(0, "end")

    # take Image button
    # image
    takeImg = tk.Button(
        ImageUI,
        text="📸 Capture Face",
        command=take_image,
        bd=10,
        font=("Verdana", 16, "bold"),
        bg="#3b82f6",  # Modern blue background
        fg="white",  # White text
        height=2,
        width=14,
        relief=RIDGE,
        activebackground="#2563eb",
        cursor="hand2",
    )
    takeImg.place(x=130, y=350)

    def train_image():
        trainImage.TrainImage(
            haarcasecade_path,
            trainimage_path,
            trainimagelabel_path,
            message,
            text_to_speech,
        )

    # train Image function call
    trainImg = tk.Button(
        ImageUI,
        text="🤖 Train Model",
        command=train_image,
        bd=10,
        font=("Verdana", 16, "bold"),
        bg="#10b981",  # Modern green background
        fg="white",  # White text
        height=2,
        width=14,
        relief=RIDGE,
        activebackground="#059669",
        cursor="hand2",
    )
    trainImg.place(x=360, y=350)


r = tk.Button(
    window,
    text="➕ Register Student",
    command=TakeImageUI,
    bd=10,
    font=("Verdana", 16, "bold"),
    bg="#3b82f6",
    fg="white",
    height=2,
    width=17,
    activebackground="#2563eb",
    cursor="hand2",
)
r.place(x=100, y=520)


def automatic_attedance():
    automaticAttedance.subjectChoose(text_to_speech)


r = tk.Button(
    window,
    text="✓ Mark Attendance",
    command=automatic_attedance,
    bd=10,
    font=("Verdana", 16, "bold"),
    bg="#10b981",
    fg="white",
    height=2,
    width=17,
    activebackground="#059669",
    cursor="hand2",
)
r.place(x=600, y=520)


def view_attendance():
    show_attendance.subjectchoose(text_to_speech)


r = tk.Button(
    window,
    text="📊 View Reports",
    command=view_attendance,
    bd=10,
    font=("Verdana", 16, "bold"),
    bg="#8b5cf6",
    fg="white",
    height=2,
    width=17,
    activebackground="#7c3aed",
    cursor="hand2",
)
r.place(x=1000, y=520)
r = tk.Button(
    window,
    text="❌ EXIT",
    bd=10,
    command=quit,
    font=("Verdana", 16, "bold"),
    bg="#ef4444",
    fg="white",
    height=2,
    width=17,
    activebackground="#dc2626",
    cursor="hand2",
)
r.place(x=600, y=660)


window.mainloop()
