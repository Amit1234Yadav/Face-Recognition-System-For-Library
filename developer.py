from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2


class Developer:
    def __init__(self, root):
        self.root = root
        # Uncomment and set the geometry if needed
        self.root.geometry("1390x790+0+0")
        self.root.title("Developer Details")
        

        title_lbl=Label(self.root,text="DEVELOPER",font=("times new roman",30,"bold"),bg="white",fg="darkgreen")
        title_lbl.place(x=0,y=0,width=1290,height=40)
         # bg image
        img3=Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\image4.jpg")
        img3=img3.resize((1240,790),Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        bg_img=Label(self.root,image=self.photoimg3)
        bg_img.place(x=0,y=50,width=1240,height=790)
        
        # frame
        main_frame=Frame(bg_img,bd=2)
        main_frame.place(x=600,y=0,width=700,height=450)

        img_left1=Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\myimage.webp")
        img_left1=img_left1.resize((200,200),Image.Resampling.LANCZOS)
        self.photoimg_left1=ImageTk.PhotoImage(img_left1)

        bg_img=Label(main_frame,image=self.photoimg_left1)
        bg_img.place(x=500,y=0,width=200,height=200)

        # developer info
        title_lbl=Label(main_frame,text="Hello my name is Amit",font=("times new roman",20,),bg="white",fg="black")
        title_lbl.place(x=0,y=5)

        title_lbl=Label(main_frame,text="I am  a Sofware Developer",font=("times new roman",20,),bg="white",fg="black")
        title_lbl.place(x=0,y=50)

        img_left2=Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\imgright.webp")
        img_left2=img_left2.resize((500,300),Image.Resampling.LANCZOS)
        self.photoimg_left2=ImageTk.PhotoImage(img_left2)

        bg_img=Label(main_frame,image=self.photoimg_left2)
        bg_img.place(x=0,y=200,width=500,height=300)


if __name__ == "__main__":
    root = Tk()
    obj = Developer(root)
    root.mainloop()