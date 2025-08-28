from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
from time import strftime
from datetime import datetime
import cv2
import os
import numpy as np


class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1390x790+0+0")
        self.root.title("Face Recognition System")

        title_lbl = Label(self.root, text="FACE RECOGNITION", font=("times new roman", 30, "bold"), bg="white", fg="green")
        title_lbl.place(x=0, y=0, width=1390, height=40)

        # Left Image
        img_left_face = Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\trainimage.jpg")
        img_left_face = img_left_face.resize((630, 570), Image.Resampling.LANCZOS)
        self.photoimg_left_face = ImageTk.PhotoImage(img_left_face)

        f_lbl = Label(self.root, image=self.photoimg_left_face)
        f_lbl.place(x=0, y=45, width=630, height=570)

        # Right Image
        img_right_face = Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\faceimg.jpg")
        img_right_face = img_right_face.resize((665, 570), Image.Resampling.LANCZOS)
        self.photoimg_right_face = ImageTk.PhotoImage(img_right_face)

        f1_lbl = Label(self.root, image=self.photoimg_right_face)
        f1_lbl.place(x=610, y=45, width=665, height=570)

        # Button
        b1_1 = Button(f1_lbl, text="Face Recognition", cursor="hand2", command=self.face_recog,
                      font=("times new roman", 15, "bold"), bg="darkblue", fg="green")
        b1_1.place(x=260, y=510, width=170, height=35)

    # ====================== Attendance ========================
    def mark_attendance(self, student_id, roll_no, name, department):
        with open("amit.csv", "r+", newline="\n") as f:
            myDataList = f.readlines()
            attendance_records = []

            for line in myDataList:
                entry = line.strip().split(",")
                attendance_records.append(entry)

            now = datetime.now()
            current_date = now.strftime("%d/%m/%Y")
            current_time = now.strftime("%H:%M:%S")

            # Check if already checked in today
            for record in attendance_records:
                if (
                    record[0] == student_id
                    and record[1] == roll_no
                    and record[2] == name
                    and record[3] == department
                    and record[5] == current_date
                ):
                    # Update checkout time
                    record[6] = current_time
                    f.seek(0)
                    f.truncate()
                    for r in attendance_records:
                        f.write(",".join(r) + "\n")
                    print("Checkout time recorded.")
                    return

            # New check-in
            new_record = [
                student_id,
                roll_no,
                name,
                department,
                current_time,  # Check-in time
                current_date,  # Date
                ""             # Checkout time
            ]
            attendance_records.append(new_record)

            f.seek(0)
            f.truncate()
            for r in attendance_records:
                f.write(",".join(r) + "\n")
            print("Check-in time recorded.")

    # ====================== Face Recognition ==================
    def face_recog(self):
        def draw_boundray(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)
            coord = []

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
                id, predict = clf.predict(gray_image[y:y + h, x:x + w])
                confidence = int((100 * (1 - predict / 300)))

                # ================== Database Fetch (FIXED) ==================
                conn = mysql.connector.connect(host="localhost", user="root", password="Amit@#1234", database="face_recognition")
                my_cursor = conn.cursor()

                my_cursor.execute("SELECT StudentID, RollNo, StudentName, Department FROM student1 WHERE StudentID=%s", (id,))
                result = my_cursor.fetchone()
                conn.close()

                if result:
                    i, r, n, d = result
                else:
                    i, r, n, d = "Unknown", "Unknown", "Unknown", "Unknown"

                # ================== Display ==================
                if confidence > 70:
                    cv2.putText(img, f"ID:{i}", (x, y - 75), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 3)
                    cv2.putText(img, f"Roll No:{r}", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 3)
                    cv2.putText(img, f"Name:{n}", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 3)
                    cv2.putText(img, f"Department:{d}", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 3)
                    self.mark_attendance(str(i), str(r), str(n), str(d))
                else:
                    cv2.rectangle(img, (x, y), (x + w, y + h), (250, 0, 255), 3)
                    cv2.putText(img, "Unknown Face", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 3)

                coord = [x, y, w, h]

            return coord

        def recognize(img, clf, faceCascade):
            coord = draw_boundray(img, faceCascade, 1.1, 10, (255, 25, 255), "Face", clf)
            return img

        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        video_cap = cv2.VideoCapture(0)

        while True:
            ret, img = video_cap.read()
            img = recognize(img, clf, faceCascade)
            cv2.imshow("Welcome To Face Recognition", img)

            if cv2.waitKey(1) == 13:  # Enter key to stop
                break

        video_cap.release()
        cv2.destroyAllWindows()


# ====================== Run App ==================
if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()
