
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import csv

class Student:
    def __init__(self, student_id, first_name, last_name, birth_date, grades=None):
        self.student_id = student_id
        self.first_name = first_name
        self.last_name = last_name
        try:
            datetime.strptime(birth_date, "%Y-%m-%d")
        except ValueError:
            raise ValueError("birth_date must be in 'YYYY-MM-DD' format")
        self.birth_date = birth_date
        self.grades = grades if grades is not None else {}

    def __str__(self):
        grades_str = ", ".join([f"{subject}: {grade}" for subject, grade in self.grades.items()])
        return f"{self.first_name} {self.last_name} (ID: {self.student_id}), born on {self.birth_date} | Grades: {grades_str if grades_str else 'No grades'}"
    
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    def is_passing(self, subject=None):
        if subject:
            return self.grades.get(subject) in ['A', 'B', 'C']
        return all(grade in ['A', 'B', 'C'] for grade in self.grades.values())
    
    def get_age(self):
        birth_date = datetime.strptime(self.birth_date, "%Y-%m-%d")
        today = datetime.now()
        age = today.year - birth_date.year
        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age -= 1
        return age
    
    def add_grade(self, subject, grade):
        if grade not in ['A', 'B', 'C', 'D', 'F']:
            raise ValueError("Grade must be one of A, B, C, D, F")
        self.grades[subject] = grade

    def get_numeric_grade(self, subject):
        grade_values = {'A': 4, 'B': 3, 'C': 2, 'D': 1, 'F': 0}
        return grade_values.get(self.grades.get(subject, 'F'), 0)

class Teacher:
    def __init__(self, teacher_id, first_name, last_name, subject):
        self.teacher_id = teacher_id
        self.first_name = first_name
        self.last_name = last_name
        self.subject = subject

    def __str__(self):
        return f"{self.first_name} {self.last_name} (ID: {self.teacher_id}), teaches {self.subject}"

class ClassroomApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Classroom Management System")
        self.root.geometry("900x700")

        # لیست دانشجوها
        self.students = [
            Student("S001", "Sara", "Skp", "2005-05-15", {"Math": "C"}),
            Student("S002", "Alex", "Doe", "2004-08-22", {"Math": "B"}),
            Student("S003", "John", "Smith", "2005-12-30", {"Math": "A"}),
            Student("S004", "Emily", "Davis", "2003-03-10", {"Math": "D"}),
            Student("S005", "Michael", "Brown", "2004-11-05", {"Math": "B"}),
            Student("S006", "Olivia", "Wilson", "2005-07-19", {"Math": "A"}),
            Student("S007", "Daniel", "Taylor", "2003-09-25", {"Math": "C"}),
            Student("S008", "Sophia", "Anderson", "2004-02-14", {"Math": "B"}),
            Student("S009", "James", "Thomas", "2005-06-30", {"Math": "A"}),
            Student("S010", "Isabella", "Jackson", "2003-12-01", {"Math": "D"})
        ]
        self.teacher = Teacher("T001", "Asareh", "Skp", "Math")

        # فریم اصلی
        self.main_frame = ttk.Frame(self.root, padding="10")
        self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # نمایش معلم
        ttk.Label(self.main_frame, text=f"Teacher: {self.teacher}").grid(row=0, column=0, columnspan=2, pady=5)

        # آمار جمعی کلاس
        self.class_stats_label = ttk.Label(self.main_frame, text="")
        self.class_stats_label.grid(row=0, column=2, pady=5)
        self.update_class_stats()

        # جدول دانشجوها
        self.tree = ttk.Treeview(self.main_frame, columns=("ID", "Name", "Age", "Grade", "Passing"), show="headings")
        self.tree.heading("ID", text="Student ID")
        self.tree.heading("Name", text="Full Name")
        self.tree.heading("Age", text="Age")
        self.tree.heading("Grade", text="Math Grade")
        self.tree.heading("Passing", text="Passing")
        self.tree.grid(row=1, column=0, columnspan=3, pady=5, sticky=(tk.W, tk.E))

        # پر کردن جدول
        self.update_student_table()

        # فریم برای ورودی‌ها
        self.input_frame = ttk.Frame(self.main_frame)
        self.input_frame.grid(row=2, column=0, columnspan=3, pady=10)

        # ورودی‌ها برای اضافه کردن دانشجو
        ttk.Label(self.input_frame, text="Student ID:").grid(row=0, column=0, padx=5)
        self.id_entry = ttk.Entry(self.input_frame)
        self.id_entry.grid(row=0, column=1, padx=5)

        ttk.Label(self.input_frame, text="First Name:").grid(row=0, column=2, padx=5)
        self.fname_entry = ttk.Entry(self.input_frame)
        self.fname_entry.grid(row=0, column=3, padx=5)

        ttk.Label(self.input_frame, text="Last Name:").grid(row=0, column=4, padx=5)
        self.lname_entry = ttk.Entry(self.input_frame)
        self.lname_entry.grid(row=0, column=5, padx=5)

        ttk.Label(self.input_frame, text="Birth Date (YYYY-MM-DD):").grid(row=1, column=0, padx=5)
        self.bdate_entry = ttk.Entry(self.input_frame)
        self.bdate_entry.grid(row=1, column=1, padx=5)

        ttk.Label(self.input_frame, text="Math Grade:").grid(row=1, column=2, padx=5)
        self.grade_entry = ttk.Entry(self.input_frame)
        self.grade_entry.grid(row=1, column=3, padx=5)

        # دکمه اضافه کردن دانشجو
        ttk.Button(self.input_frame, text="Add Student", command=self.add_student).grid(row=2, column=0, columnspan=6, pady=5)

        # دکمه‌های چارت
        ttk.Button(self.main_frame, text="Grade Distribution (Bar)", command=self.show_grade_chart).grid(row=3, column=0, pady=5)
        ttk.Button(self.main_frame, text="Passing Percentage (Pie)", command=self.show_passing_pie_chart).grid(row=3, column=1, pady=5)
        ttk.Button(self.main_frame, text="Age Distribution (Pie)", command=self.show_age_pie_chart).grid(row=3, column=2, pady=5)
        ttk.Button(self.main_frame, text="Age vs Grade (Scatter)", command=self.show_age_vs_grade_scatter).grid(row=3, column=3, pady=5)

        # دکمه ذخیره به CSV
        ttk.Button(self.main_frame, text="Save to CSV", command=self.save_to_csv).grid(row=4, column=0, pady=5)

        # فریم برای نمایش چارت
        self.chart_frame = ttk.Frame(self.root)
        self.chart_frame.grid(row=5, column=0, columnspan=3, pady=10)

    def update_student_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for student in self.students:
            self.tree.insert("", tk.END, values=(
                student.student_id,
                student.get_full_name(),
                student.get_age(),
                student.grades.get("Math", "N/A"),
                "Yes" if student.is_passing("Math") else "No"
            ))

    def update_class_stats(self):
        if not self.students:
            self.class_stats_label.config(text="No students")
            return
        avg_grade = sum(student.get_numeric_grade("Math") for student in self.students) / len(self.students)
        if avg_grade > 3.0:
            status = "Strong"
        elif avg_grade >= 2.0:
            status = "Middle"
        else:
            status = "weak"
        self.class_stats_label.config(text=f"Class average : {avg_grade:.2f} | Status: {status}")

    def add_student(self):
        try:
            student_id = self.id_entry.get()
            first_name = self.fname_entry.get()
            last_name = self.lname_entry.get()
            birth_date = self.bdate_entry.get()
            grade = self.grade_entry.get()

            if not all([student_id, first_name, last_name, birth_date, grade]):
                messagebox.showerror("Error", "All fields are required!")
                return

            new_student = Student(student_id, first_name, last_name, birth_date)
            new_student.add_grade("Math", grade)
            self.students.append(new_student)
            self.update_student_table()
            self.update_class_stats()

            self.id_entry.delete(0, tk.END)
            self.fname_entry.delete(0, tk.END)
            self.lname_entry.delete(0, tk.END)
            self.bdate_entry.delete(0, tk.END)
            self.grade_entry.delete(0, tk.END)

        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def show_grade_chart(self):
        self.clear_chart()
        grades = [student.grades.get("Math", "F") for student in self.students]
        grade_counts = {
            'A': grades.count('A'),
            'B': grades.count('B'),
            'C': grades.count('C'),
            'D': grades.count('D'),
            'F': grades.count('F')
        }

        fig, ax = plt.subplots()
        ax.bar(grade_counts.keys(), grade_counts.values(), color=['#4CAF50', '#2196F3', '#FFC107', '#FF5722', '#9E9E9E'])
        ax.set_xlabel('Grades')
        ax.set_ylabel('Number of Students')
        ax.set_title('Math Grade Distribution')

        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack()

    def show_passing_pie_chart(self):
        self.clear_chart()
        passing_count = sum(1 for student in self.students if student.is_passing("Math"))
        non_passing_count = len(self.students) - passing_count

        fig, ax = plt.subplots()
        ax.pie([passing_count, non_passing_count], labels=['passed','refused'], colors=['#4CAF50', '#FF5722'], autopct='%1.1f%%')
        ax.set_title('Passing Percentage in Math')

        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack()

    def show_age_pie_chart(self):
        self.clear_chart()
        teen = sum(1 for student in self.students if student.get_age() < 18)
        young = sum(1 for student in self.students if 18 <= student.get_age() <= 25)
        adult = sum(1 for student in self.students if student.get_age() > 25)

        fig, ax = plt.subplots()
        ax.pie([teen, young, adult], labels=['under 18 (<18)', 'youngs (18-25)', 'adualts (>25)'], colors=['#2196F3', '#FFC107', '#9E9E9E'], autopct='%1.1f%%')
        ax.set_title('توزیع سنی کلاس')

        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack()

    def show_age_vs_grade_scatter(self):
        self.clear_chart()
        ages = [student.get_age() for student in self.students]
        grades_num = [student.get_numeric_grade("Math") for student in self.students]

        fig, ax = plt.subplots()
        ax.scatter(ages, grades_num, color='#4CAF50')
        ax.set_xlabel('Age')
        ax.set_ylabel(' Numeric marks(A=4, F=0)')
        ax.set_title('Age vs Math Grade')

        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack()

    def clear_chart(self):
        for widget in self.chart_frame.winfo_children():
            widget.destroy()

    def save_to_csv(self):
        with open("students.csv", mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Student ID", "First Name", "Last Name", "Birth Date", "Math Grade"])
            for student in self.students:
                writer.writerow([student.student_id, student.first_name, student.last_name, student.birth_date, student.grades.get("Math", "N/A")])
        messagebox.showinfo("Success", "Students saved to students.csv")

# اجرای برنامه
root = tk.Tk()
app = ClassroomApp(root)
root.mainloop()