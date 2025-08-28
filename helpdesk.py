from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2


class HELP_DESK:
    def __init__(self, root):
        self.root = root
        # Uncomment and set the geometry if needed
        self.root.geometry("1390x790+0+0")
        self.root.title("Helpdesk Details")
        

        title_lbl=Label(self.root,text="HELP DESK",font=("times new roman",30,"bold"),bg="white",fg="darkgreen")
        title_lbl.place(x=0,y=0,width=1290,height=40)
         # bg image
        img3=Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\helpimage.jpg")
        img3=img3.resize((1240,790),Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        bg_img=Label(self.root,image=self.photoimg3)
        bg_img.place(x=0,y=50,width=1240,height=790)

        title_lbl=Label(bg_img,text="Email ID:yamit8694@gmail.com",font=("times new roman",30,"bold"),bg="white",fg="blue")
        title_lbl.place(x=0,y=49)


if __name__ == "__main__":
    root = Tk()
    obj = HELP_DESK(root)
    root.mainloop()