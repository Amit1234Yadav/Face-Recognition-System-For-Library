import csv
import os
from datetime import datetime
from tkinter import *
from tkinter import ttk
from tkinter import messagebox


class Attendance:
    def __init__(self, root):
        self.root = root
        self.root.title("Attendance Management System")
        self.root.geometry("1280x720+0+0")

        # variables
        self.var_id = StringVar()
        self.var_roll = StringVar()
        self.var_name = StringVar()
        self.var_dep = StringVar()
        self.var_time_in = StringVar()
        self.var_date = StringVar()
        self.var_time_out = StringVar()

        # Title
        lbl_title = Label(self.root, text="Attendance Management System", font=("times new roman", 30, "bold"))
        lbl_title.pack(side=TOP, fill=X)

        # Table Frame
        table_frame = Frame(self.root, bd=2, relief=RIDGE)
        table_frame.place(x=10, y=70, width=1250, height=600)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.AttendanceReportTable = ttk.Treeview(table_frame,
                                                  columns=("id", "roll", "name", "dep", "time_in", "date", "time_out"),
                                                  xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)

        self.AttendanceReportTable.heading("id", text="Student ID")
        self.AttendanceReportTable.heading("roll", text="Roll No")
        self.AttendanceReportTable.heading("name", text="Name")
        self.AttendanceReportTable.heading("dep", text="Department")
        self.AttendanceReportTable.heading("time_in", text="Time In")
        self.AttendanceReportTable.heading("date", text="Date")
        self.AttendanceReportTable.heading("time_out", text="Time Out")

        self.AttendanceReportTable["show"] = "headings"

        self.AttendanceReportTable.column("id", width=100)
        self.AttendanceReportTable.column("roll", width=100)
        self.AttendanceReportTable.column("name", width=100)
        self.AttendanceReportTable.column("dep", width=100)
        self.AttendanceReportTable.column("time_in", width=100)
        self.AttendanceReportTable.column("date", width=100)
        self.AttendanceReportTable.column("time_out", width=100)

        self.AttendanceReportTable.pack(fill=BOTH, expand=1)

        self.fetch_data()

    # ------------------ Attendance Mark Function ------------------
    def mark_attendance(self, id, roll, name, dep):
        filename = "amit.csv"
        now = datetime.now()
        date = now.strftime("%d/%m/%Y")
        time = now.strftime("%H:%M:%S")

        rows = []
        found = False

        # Read file
        if os.path.exists(filename):
            with open(filename, "r") as f:
                reader = csv.reader(f)
                rows = list(reader)

            # Check if record already exists for same student on same date
            for row in rows:
                if row[0] == str(id) and row[5] == date:
                    row[6] = time  # update checkout time
                    found = True
                    break

        # If new entry
        if not found:
            rows.append([id, roll, name, dep, time, date, time])

        # Write back to CSV
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(rows)

    # ------------------ Fetch Data ------------------
    def fetch_data(self):
        filename = "amit.csv"
        if os.path.exists(filename):
            with open(filename, "r") as f:
                reader = csv.reader(f)
                self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
                for row in reader:
                    self.AttendanceReportTable.insert("", END, values=row)


if __name__ == "__main__":
    root = Tk()
    obj = Attendance(root)
    root.mainloop()
