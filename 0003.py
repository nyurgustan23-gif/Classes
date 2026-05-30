class Student:

    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
        
    def rate_lecture(self, lecturer, course, grade):
        if (
            isinstance(lecturer, Lecturer)
            and isinstance(self, Student) 
            and course in lecturer.courses_attached 
            and course in self.courses_in_progress
        ):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'
        
    def get_aver_grade(self):
        all_grades = [
            grade 
            for grades_list in self.grades.values() 
            for grade in grades_list
            ]
        return sum(all_grades) / len(all_grades) if self.grades else 0.0
    
    def __str__(self):
        return (
            f'Имя: {self.name}\n'
            f'Фамилия: {self.surname}\n'
            f'Средняя оценка за домашние задания: {self.get_aver_grade()}\n'
            f'Курсы в процессе изучения: {', '.join(self.courses_in_progress)}\n'
            f'Завершенные курсы: {', '.join(self.finished_courses)}'
        )
    
    def __gt__(self, other):
        return self.get_aver_grade() > other.get_aver_grade()
    
    def __lt__(self, other):
        return self.get_aver_grade() < other.get_aver_grade()
    
    def __ne__(self, other):
        return self.get_aver_grade() != other.get_aver_grade()
    
    def __eq__(self, other):
        return self.get_aver_grade() == other.get_aver_grade()

    def __le__(self, other):
        return self.get_aver_grade() <= other.get_aver_grade()
    
    def __ge__(self, other):
        return self.get_aver_grade() >= other.get_aver_grade()
    
    def aver_of_course(students_list, course):
        grades_sum = 0
        grades_count = 0
        for student in students_list:
            if course in student.grades:
                grades_sum += sum(student.grades[course])
                grades_count += len(student.grades[course])
        return round(grades_sum / grades_count, 1)

class Mentor:

    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
        
    def rate_hw(self, student, course, grade):
        if (
            isinstance(self, Reviewer)
            and isinstance(student, Student) 
            and course in self.courses_attached 
            and course in student.courses_in_progress
        ):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'
        
    def get_aver_grade(self):
        all_grades = [
            grade 
            for grades_list in self.grades.values() 
            for grade in grades_list
            ]
        return round(sum(all_grades) / len(all_grades), 1) if self.grades else 0.0
    

class Lecturer(Mentor):

    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
    
    def __str__(self):
        return (
            f'Имя: {self.name}\n'
            f'Фамилия: {self.surname}\n'
            f'Средняя оценка за лекции: {self.get_aver_grade()}'
        )
    
    def __gt__(self, other):
        return self.get_aver_grade() > other.get_aver_grade()
    
    def __lt__(self, other):
        return self.get_aver_grade() < other.get_aver_grade()
    
    def __ne__(self, other):
        return self.get_aver_grade() != other.get_aver_grade()
    
    def __eq__(self, other):
        return self.get_aver_grade() == other.get_aver_grade()

    def __le__(self, other):
        return self.get_aver_grade() <= other.get_aver_grade()
    
    def __ge__(self, other):
        return self.get_aver_grade() >= other.get_aver_grade()
    
    def aver_of_course(lecturers_list, course):
        grades_sum = 0
        grades_count = 0
        for lecture in lecturers_list:
            if course in lecturer.grades:
                grades_sum += sum(lecturer.grades[course])
                grades_count += len(lecturer.grades[course])
        return round(grades_sum / grades_count, 1)
    

class Reviewer(Mentor):

    def __init__(self, name, surname):
        super().__init__(name, surname)
 
    def __str__(self):
        return (
            f'Имя: {self.name}\n'
            f'Фамилия: {self.surname}'
        )
         
student = Student('Student', 'Some', 'male')
student.courses_in_progress += ['Python']
student.courses_in_progress += ['Git']
student2 = Student('Girl_student', 'Some', 'female')
student2.courses_in_progress += ['Python']
student2.courses_in_progress += ['Git']

mentor = Mentor('INeedThere', 'OrNot')
mentor2 = Mentor('AllOfUs', 'Matter')

rev_man = Reviewer('First', 'Reviewer')
rev_man.courses_attached += ['Python']
rev_man2 = Reviewer('Second', 'Reviewer')
rev_man2.courses_attached += ['Git']

rev_man.rate_hw(student, 'Python', 10)
rev_man2.rate_hw(student, 'Git', 8)

rev_man.rate_hw(student2, 'Python', 9)
rev_man2.rate_hw(student2, 'Git', 9)

lecturer = Lecturer('Yellow', 'Big')
lecturer.courses_attached += ['Python']

lecturer2 = Lecturer('Green', 'Good')
lecturer2.courses_attached += ['Git']

student.rate_lecture(lecturer, 'Python', 10)
student2.rate_lecture(lecturer, 'Python', 10)

print(student)
print(student2)
print(lecturer)
print(lecturer2)
print(rev_man)
print(rev_man2)

stl = [student, student2]
print(Student.aver_of_course(stl, 'Python'))

lecl = [lecturer, lecturer2]
print(Lecturer.aver_of_course(lecl, 'Python'))