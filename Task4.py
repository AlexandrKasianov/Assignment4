processed_results = [
{'student_name': 'Анна', 'score': 91, 'passed': True},
{'student_name': 'Богдан', 'score': 58, 'passed': False},
{'student_name': 'Вікторія', 'score': 75, 'passed': True},
{'student_name': 'Григорій', 'score': 45, 'passed': False}
]
#Створіть новий, порожній список successful_students.
successful_students = []
#Пройдіться циклом по списку processed_results. Якщо значення ключа "passed" для студента дорівнює True додайте весь словник цього студента до списку successful_students.
#Для нового списку successful_students:
for key in processed_results:
    if key["passed"] == True:
        successful_students.append(key)
#Виведіть, скільки всього студентів склали іспит.
a = len(successful_students)
print("Всього склали іспит:" , a)
#Обчисліть та виведіть їхній середній бал
b = 0
for key in successful_students:
    b += key["score"]
print("Середній бал:", b // a)