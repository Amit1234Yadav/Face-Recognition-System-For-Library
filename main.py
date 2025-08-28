from tkinter import *
from tkinter import ttk
import tkinter.messagebox
from PIL import Image, ImageTk
from student import Student
import os
import tkinter
from train import Train
from face_recognition import Face_Recognition
from attendance import Attendance
from developer import Developer
from helpdesk import HELP_DESK

class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        # Uncomment and set the geometry if needed
        self.root.geometry("1390x790+0+0")
        self.root.title("Face Recognition System")

        # first image
        img=Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\image1.jpeg")
        img = img.resize((400, 130), Image.Resampling.LANCZOS) 
        self.photoimg=ImageTk.PhotoImage(img)

        f_lbl=Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0,width=400,height=130)


        # second image
        img1=Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\face_detector.png")
        img1=img1.resize((500,130),Image.Resampling.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)

        f_lbl=Label(self.root,image=self.photoimg1)
        f_lbl.place(x=400,y=0,width=500,height=130)


        # third image
        img2=Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\image1.jpeg")
        img2=img2.resize((400,130),Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)

        f_lbl=Label(self.root,image=self.photoimg2)
        f_lbl.place(x=900,y=0,width=400,height=130)

        # bg image
        img3=Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\image4.jpg")
        img3=img3.resize((1290,600),Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        bg_img=Label(self.root,image=self.photoimg3)
        bg_img.place(x=0,y=130,width=1290,height=600)

        title_lbl=Label(bg_img,text="FACE RECOGNITION  ATTENDENCE SYSTEM SOFTWARE",font=("times new roman",30,"bold"),bg="white",fg="red")
        title_lbl.place(x=0,y=0,width=1290,height=40)

        # student button
        img5=Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\image5.jpg")
        img5=img5.resize((180,180),Image.Resampling.LANCZOS)
        self.photoimg5=ImageTk.PhotoImage(img5)
        
        b1=Button(bg_img,image=self.photoimg5,command=self.student_details,cursor="hand2")
        b1.place(x=200,y=100,width=180,height=180)

        b1_1=Button(bg_img,text="Student Details",command=self.student_details,cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=200,y=240,width=180,height=40)


        # face detector button
        img55=Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\image6.jpeg")
        img55=img55.resize((180,180),Image.Resampling.LANCZOS)
        self.photoimg55=ImageTk.PhotoImage(img55)
        
        b1=Button(bg_img,image=self.photoimg55,command=self.face_train,cursor="hand2")
        b1.place(x=420,y=100,width=180,height=180)

        b1_1=Button(bg_img,text="Face Detector",command=self.face_train,cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=420,y=240,width=180,height=40)


        # attendence  button
        img66=Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\attendence.png")
        img66=img66.resize((180,180),Image.Resampling.LANCZOS)
        self.photoimg66=ImageTk.PhotoImage(img66)
        
        b1=Button(bg_img,image=self.photoimg66,cursor="hand2",command=self.attendence_data)
        b1.place(x=640,y=100,width=180,height=180)

        b1_1=Button(bg_img,text="Attendence ",cursor="hand2",command=self.attendence_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=640,y=240,width=180,height=40)


        # help desk  button
        img7=Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\image7.png")
        img7=img7.resize((180,180),Image.Resampling.LANCZOS)
        self.photoimg7=ImageTk.PhotoImage(img7)
        
        b1=Button(bg_img,image=self.photoimg7,cursor="hand2",command=self.help_data)
        b1.place(x=860,y=100,width=180,height=180)

        b1_1=Button(bg_img,text="Help Desk ",cursor="hand2",command=self.help_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=860,y=240,width=180,height=40)


         # train face button
        img8=Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\train_photo.jpeg")
        img8=img8.resize((180,180),Image.Resampling.LANCZOS)
        self.photoimg8=ImageTk.PhotoImage(img8)
        
        b1=Button(bg_img,image=self.photoimg8,command=self.train_data,cursor="hand2")
        b1.place(x=200,y=300,width=180,height=180)

        b1_1=Button(bg_img,text="Train Data",command=self.train_data,cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=200,y=450,width=180,height=40)


        # photos button
        img9=Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\photo1.jpeg")
        img9=img9.resize((180,180),Image.Resampling.LANCZOS)
        self.photoimg9=ImageTk.PhotoImage(img9)
        
        b1=Button(bg_img,image=self.photoimg9,cursor="hand2",command=self.open_img,)
        b1.place(x=420,y=300,width=180,height=180)

        b1_1=Button(bg_img,text="Photos",cursor="hand2",command=self.open_img,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=420,y=450,width=180,height=40)



         # developer button
        img10=Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\developer.jpg")
        img10=img10.resize((180,180),Image.Resampling.LANCZOS)
        self.photoimg10=ImageTk.PhotoImage(img10)
        
        b1=Button(bg_img,image=self.photoimg10,cursor="hand2",command=self.developer_data)
        b1.place(x=640,y=300,width=180,height=180)

        b1_1=Button(bg_img,text="Developer",cursor="hand2",command=self.developer_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=640,y=450,width=180,height=40)
        

          # exit button
        img11=Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\exit_image.jpeg")
        img11=img11.resize((180,180),Image.Resampling.LANCZOS)
        self.photoimg11=ImageTk.PhotoImage(img11)
        
        b1=Button(bg_img,image=self.photoimg11,cursor="hand2",command=self.iExit)
        b1.place(x=860,y=300,width=180,height=180)

        b1_1=Button(bg_img,text="Exit ",cursor="hand2",command=self.iExit,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=860,y=450,width=180,height=40)


# opening of the photo img into photos main file
    def open_img(self):
        os.startfile("data")
    # function for exit 
    def iExit(self):
        self.iExit=tkinter.messagebox.askyesno("Face Recognition","Are u sure want to exit",parent=self.root)
        if self.iExit >0:
            self.root.destroy()
        else:
            return 




    def student_details(self):
        self.new_window=Toplevel(self.root)
        self.app=Student(self.new_window)

    # main function button for train data this is a function
    def train_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Train(self.new_window)


    def face_train(self):
        self.new_window=Toplevel(self.root)
        self.app=Face_Recognition(self.new_window)

    def attendence_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Attendance(self.new_window)

    def developer_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Developer(self.new_window)

    def help_data(self):
        self.new_window=Toplevel(self.root)
        self.app=HELP_DESK(self.new_window)
        

        # Additional UI components or functionalities can be added here
        # e.g., label = Label(self.root, text="Welcome to Face Recognition System").pack()

if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()
