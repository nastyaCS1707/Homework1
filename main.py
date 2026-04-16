class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def average_grade(self, course_grades):
        sum = 0
        count = 0
        for grades in course_grades.values():
            for grade in grades:
                sum += grade
                count += 1
        return sum / count

    def __str__(self):
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за домашние задания: {self.average_grade(self.grades)}\n'
                f'Курсы в процессе изучения:{self.courses_in_progress}\n'
                f'Завершенные курсы: {self.finished_courses}')

    def __eq__(self, student):
        if self.average_grade(self.grades) > student.average_grade(student.grades):
            print(f'{self.name} {self.surname} учится лучше чем {student.name} {student.surname}')
        elif self.average_grade(self.grades) < student.average_grade(student.grades):
            print(f'{student.name} {student.surname} учится лучше чем {self.name} {self.surname}')
        else:
            print(f'У учеников {self.name} {self.surname} и {student.name} {student.surname} одинаковый средний балл за домашние задания')

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self, course_grades):
        sum = 0
        count = 0
        for grades in course_grades.values():
            for grade in grades:
                sum += grade
                count += 1
        return sum / count

    def __str__(self):
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за лекции: {self.average_grade(self.grades)}')

    def __eq__(self, lecturer):
        if self.average_grade(self.grades) > lecturer.average_grade(lecturer.grades):
            print(f'{self.name} {self.surname} преподает лучше чем {lecturer.name} {lecturer.surname}')
        elif self.average_grade(self.grades) < lecturer.average_grade(lecturer.grades):
            print(f'{lecturer.name} {lecturer.surname} преподает лучше чем {self.name} {self.surname}')
        else:
            print(f'У лекторов {self.name} {self.surname} и {lecturer.name} {lecturer.surname} одинаковый средний балл за лекции')

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}')

def average_grade_student_on_course(students, course):
    grades = []
    result = 0
    for student in students:
       if course in student.courses_in_progress and course in student.grades:
           grades += student.grades[course]
           result = sum(grades)/len(grades)
       else:
           print(f'У студента {student.name} нет такого курса или нет оценок по этому курсу')
    return f'Средний балл студентов по курсу {course}: {round(result,2)}'

def average_grade_lecturers_on_course(lecturers, course):
    grades = []
    result = 0
    for lecturer in lecturers:
       if course in lecturer.courses_attached and course in lecturer.grades:
           grades += lecturer.grades[course]
           result = sum(grades)/len(grades)
       else:
           print(f'У лектора {lecturer.name} нет такого курса или нет оценок по этому курсу')
    return f'Средний балл лекторов по курсу {course}: {round(result, 2)}'

reviewer1 = Reviewer('Пётр', 'Петров')
reviewer1.courses_attached += ['Python', 'C++']

reviewer2 = Reviewer("Анатолий", "Смирнов")
reviewer2.courses_attached += ['Python', 'C++', 'Java']

lecturer1 = Lecturer('Иван', 'Иванов')
lecturer1.courses_attached += ['Python', 'C++']

lecturer2 = Lecturer('Дмитрий', 'Попов')
lecturer2.courses_attached += ['Python', 'C++', 'Java']

student1= Student('Ruoy', 'Eman', 'your_gender')
student1.courses_in_progress += ['Python', 'Java']
student1.finished_courses += ['C++']

student2 = Student('Ольга', 'Алёхина', 'Ж')
student2.courses_in_progress += ['Java','C++', 'Python']


reviewer1.rate_hw(student1, 'Python', 10)
reviewer2.rate_hw(student1,'Java' , 10)
reviewer1.rate_hw(student1, 'Python', 10)

reviewer1.rate_hw(student2, 'C++', 8)
reviewer2.rate_hw(student2, 'Python', 9)
reviewer2.rate_hw(student2, 'C++', 10)

student1.rate_lecture(lecturer1, 'Python', 7)
student1.rate_lecture(lecturer1, 'Python', 6)

student2.rate_lecture(lecturer2, 'Java', 8)
student1.rate_lecture(lecturer2, 'C++', 9)

print("______Студент______")
print(student1)
print("")
print("______Студент______")
print(student2)
print("")
print("______Лектор______")
print(lecturer1)
print("")
print("______Лектор______")
print(lecturer2)
print("")
print("______Проверяющий______")
print(reviewer1)
print("")
print("______Проверяющий______")
print(reviewer2)
print("")

print("_____Лучший студент_____")
student1.__eq__(student2)
print("")
print("_____Лучший преподаватель_____")
lecturer1.__eq__(lecturer2)
print("______________________________________")

students = [student1, student2]
print(average_grade_student_on_course(students, 'Java'))
print("______________________________________")

lecturers = [lecturer1, lecturer2]
print(average_grade_lecturers_on_course(lecturers, 'Java'))
