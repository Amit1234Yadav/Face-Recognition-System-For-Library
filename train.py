from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector  # unused here but kept since you originally included it
import cv2
import os
import numpy as np
import re
import sys

class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1390x790+0+0")
        self.root.title("Face Recognition System")

        # Title
        title_lbl = Label(self.root, text="TRAIN DATA SET",
                          font=("times new roman", 30, "bold"),
                          bg="white", fg="red")
        title_lbl.place(x=0, y=0, width=1390, height=40)

        # Top image (update paths if needed)
        try:
            img_top = Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\trainimg1.jpg")
            img_top = img_top.resize((1390, 260), Image.Resampling.LANCZOS)
            self.photoimg_top = ImageTk.PhotoImage(img_top)
            f_lbl = Label(self.root, image=self.photoimg_top)
            f_lbl.place(x=0, y=45, width=1390, height=260)
        except Exception as e:
            print("Could not load top image:", e)

        # Train button
        b1_1 = Button(self.root, text="TRAIN DATA", command=self.trian_classifier,
                      cursor="hand2", font=("times new roman", 15, "bold"),
                      bg="blue", fg="white")
        b1_1.place(x=0, y=305, width=1390, height=40)

        # Bottom image
        try:
            img_bottom = Image.open(r"C:\Users\yamit\OneDrive\Desktop\Face_Recognition_system\college_images\imgbottom1.jpeg")
            img_bottom = img_bottom.resize((1390, 270), Image.Resampling.LANCZOS)
            self.photoimg_bottom = ImageTk.PhotoImage(img_bottom)
            f_lbl2 = Label(self.root, image=self.photoimg_bottom)
            f_lbl2.place(x=0, y=345, width=1390, height=270)
        except Exception as e:
            print("Could not load bottom image:", e)

    def _extract_id_from_filename(self, filename):
        """
        Extract the first integer found in the filename and return it as int.
        If no integer found, raise ValueError.
        """
        matches = re.findall(r'\d+', filename)
        if not matches:
            raise ValueError(f"No numeric ID found in filename: {filename}")
        return int(matches[0])

    # train classifier
    def trian_classifier(self):
        data_dir = "data"  # change if your dataset folder has different name/path

        if not os.path.exists(data_dir):
            messagebox.showerror("Error", f"Data directory not found: {os.path.abspath(data_dir)}")
            return

        # build full paths and filter only image files
        allowed_ext = (".png", ".jpg", ".jpeg", ".bmp", ".tiff")
        file_paths = [os.path.join(data_dir, f) for f in os.listdir(data_dir)
                      if f.lower().endswith(allowed_ext) and os.path.isfile(os.path.join(data_dir, f))]

        if not file_paths:
            messagebox.showerror("Error", f"No image files found in {os.path.abspath(data_dir)}")
            return

        faces = []
        ids = []

        for image_path in file_paths:
            try:
                # open and convert to grayscale
                img = Image.open(image_path).convert('L')
                image_np = np.array(img, dtype='uint8')

                # extract id from filename (first integer found)
                filename = os.path.basename(image_path)
                try:
                    id_value = self._extract_id_from_filename(filename)
                except ValueError:
                    print(f"Skipping {filename}: no numeric ID in filename")
                    continue

                faces.append(image_np)
                ids.append(id_value)

                # show small preview while training (optional)
                cv2.imshow("Training", image_np)
                # small wait to allow window to refresh; not awaiting key press
                cv2.waitKey(1)

            except Exception as e:
                # skip corrupted/unreadable images but print the reason
                print(f"Skipping {image_path}, error: {e}")

        if len(faces) == 0:
            messagebox.showerror("Error", "No valid face images were found to train.")
            cv2.destroyAllWindows()
            return

        ids_np = np.array(ids)

        # Create LBPH recognizer (requires opencv-contrib-python)
        try:
            recognizer = cv2.face.LBPHFaceRecognizer_create()
        except Exception as e:
            # helpful message if opencv-contrib is missing
            messagebox.showerror("Error", "Could not create LBPH recognizer. "
                                 "Make sure opencv-contrib-python is installed.\n\n"
                                 f"Details: {e}")
            cv2.destroyAllWindows()
            return

        # Train and save classifier
        try:
            recognizer.train(faces, ids_np)
            recognizer.write("classifier.xml")
        except Exception as e:
            messagebox.showerror("Error", f"Failed during training: {e}")
            cv2.destroyAllWindows()
            return

        cv2.destroyAllWindows()
        messagebox.showinfo("Result", "Training datasets completed!!!")

if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()
