#   classroom =================>  general classes   (student, teacher, course)
#==============================>  class Student   (1- add student, 2- remove student, 3- display student , 4- update student)
#==============================>  class Teacher  (1- add teacher, 2- remove teacher, 3- display teacher , 4- update teacher)
#==============================>  class Course  (1- add course, 2- remove course, 3- display course , 4- update course)
from datetime import datetime


class Student:
    def __init__(self,first_name, last_name, birth_date, gender, class_grade, class_name, parent_name, parent_contact):
        self.first_name = first_name
        self.last_name = last_name
        self.gender = gender
        self.class_grade = class_grade
        self.class_name = class_name
        self.parent_name = parent_name
        self.parent_contact = parent_contact
        try:
            datetime.strptime(birth_date, '%Y-%m-%d')
        except ValueError :
            raise ValueError("Incorrect data format, should be YYYY-MM-DD")

        self.birth_date = birth_date


    def get_age(self):
        today = datetime.today()
        return today.year - self.birth_date.year - ((today.month, today.day)
                                                         < (self.birth_date.month, self.birth_date.day))
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
    
student1 = Student("Adam", "Smith", "F" , "c-01", "A", "John Smith", "123-456-7890", "2005-05-15")
print(student1.get_full_name()) 


class Teacher:
    def __init__(self, first_name, last_name, birth_date, subject, contract_type, contact, email):
        self.first_name = first_name
        self.last_name = last_name
        self.subject = subject
        self.contact = contact
        self.email = email
        self.contract_type = contract_type
        try:
            datetime.strptime(birth_date, '%Y-%m-%d')
        except ValueError :
            raise ValueError("Incorrect data format, should be YYYY-MM-DD")
        self.birth_date = birth_date

    def get_age(self):
        today = datetime.today()
        return today.year - self.birth_date.year - ((today.month, today.day)
                                                             < (self.birth_date.month, self.birth_date.day))
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
        
    def get_subject(self):
        return self.subject
        
    def get_contact(self):
        return self.contact
    
        


        

class Course:
    def __init__(self, course_name, course_code, teacher: Teacher, schedule, exam_date):
        self.course_name = course_name
        self.course_code = course_code
        self.teacher = teacher
        self.schedule = schedule
        try:
            datetime.strptime(exam_date, '%Y-%m-%d')
        except ValueError :
            raise ValueError("Incorrect data format, should be YYYY-MM-DD")
        self.exam_date = exam_date

    def get_course_name(self):
        return self.course_name

    def get_course_info(self):
        return f"{self.course_name} | {self.course_code} | {self.schedule} | {self.exam_date} | {self.teacher.get_full_name()}"
        
    def get_teacher(self):
        return self.teacher.get_full_name()
        
    def get_exam_date(self):
        return self.exam_date
        



class Classroom:
    pass


