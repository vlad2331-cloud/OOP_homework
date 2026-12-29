class Mentor:
     def __init__(self, name, surname):
         self.name = name
         self.surname = surname
         self.courses_attached = []


m = Mentor("Иван", "Иванов")
print(m.name)
print(m.surname)
print(m.courses_attached)

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name,surname)
        self.grades = {}

    def average_grade(self):
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        if not all_grades:
            return 0
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {self.average_grade()}"

    def __gt__(self, other):
        return self.average_grade() > other.average_grade()
    def __lt__(self, other):
        return self.average_grade() < other.average_grade()
    def __eq__(self, other):
        return self.average_grade() == other.average_grade()

class Reviewer(Mentor):
    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"

    def rate_hw(self, student, course, grade):
        if not isinstance(student, Student):
            raise ValueError("Оценку можно ставить только студенту")
        if course not in student.courses_in_progress:
            raise ValueError("Студент не изучает этот курс")
        if not isinstance(grade, int) or grade < 1 or grade > 10:
            raise ValueError("Оценка должна быть числом от 1 до 10")
        if course not in student.grades:
            student.grades[course] = []
        student.grades[course].append(grade)

class Student:
    def __init__ (self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def average_grade(self):
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        if not all_grades:
            return 0
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {self.average_grade()}\n"
                f"Курсы в процессе изучения: {', '.join(self.courses_in_progress)}\n"
                f"Завершенные курсы: {', '.join(self.finished_courses)}")


    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            raise ValueError("Оценку можно ставить только лектору")
        if course not in self.courses_in_progress:
            raise ValueError("Студент не изучает этот курс")
        if course not in lecturer.courses_attached:
            raise ValueError("Лектор не закреплён за этим курсом")
        if not isinstance(grade, int) or grade < 1 or grade > 10:
            raise ValueError("Оценка должна быть числом от 1 до 10")
        if course not in lecturer.grades:
            lecturer.grades[course] = []
        lecturer.grades[course].append(grade)

    def __gt__(self, other):
        return self.average_grade() > other.average_grade()

    def __lt__(self, other):
        return self.average_grade() < other.average_grade()

    def __eq__(self, other):
        return self.average_grade() == other.average_grade()


lecturer = Lecturer("Иван", "Иванов")
reviewer = Reviewer("Пётр", "Петров")
print(isinstance(lecturer, Mentor))
print(isinstance(reviewer, Mentor))
print(lecturer.courses_attached)
print(reviewer.courses_attached)
print(lecturer.grades)
student = Student("Алёхина", "Ольга", "Ж")
student.courses_in_progress += ["Python"]
lecturer.courses_attached += ["Python"]

student.rate_lecture(lecturer, "Python", 7)
print(lecturer.grades)
print(reviewer)
print(lecturer)
print(student)

lecturer2 = Lecturer("Пётр", "Петров")
lecturer2.courses_attached += ["Python"]
student.rate_lecture(lecturer2, "Python", 9)

print(lecturer > lecturer2)   # False (7 > 9 — нет)
print(lecturer < lecturer2)   # True  (7 < 9 — да)

def average_student_grade(students, course):
    all_grades = []
    for student in students:
        if course in student.grades:
            all_grades.extend(student.grades[course])
    if not all_grades:
        return 0
    return sum(all_grades) / len(all_grades)


def average_lecturer_grade(lecturers, course):
    all_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            all_grades.extend(lecturer.grades[course])
    if not all_grades:
        return 0
    return sum(all_grades) / len(all_grades)

# 2 лектора
lecturer1 = Lecturer("Иван", "Иванов")
lecturer2 = Lecturer("Пётр", "Петров")

# 2 проверяющих
reviewer1 = Reviewer("Анна", "Смирнова")
reviewer2 = Reviewer("Олег", "Кузнецов")

# 2 студента
student1 = Student("Ольга", "Алёхина", "Ж")
student2 = Student("Тимур", "Булыгин", "М")

lecturer1.courses_attached += ["Python"]
lecturer2.courses_attached += ["Python"]
student1.courses_in_progress += ["Python"]
student2.courses_in_progress += ["Python"]

student1.rate_lecture(lecturer1, "Python", 8)
student2.rate_lecture(lecturer2, "Python", 9)

print(average_lecturer_grade([lecturer1, lecturer2], "Python"))
print(average_student_grade([student1, student2], "Python"))

reviewer1.rate_hw(student1, "Python", 10)
reviewer1.rate_hw(student2, "Python", 8)

print(average_student_grade([student1, student2], "Python"))