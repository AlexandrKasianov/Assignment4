exam_results = [
{"student_name": "Анна", "score": 91},
{"student_name": "Богдан", "score": 58},
{"student_name": "Вікторія", "score": 75},
{"student_name": "Григорій", "score": 45}
]
passing_score = 60 # Прохідний бал
#Напишіть цикл, який проходить по кожному словнику у списку exam_results
for key in exam_results:
#Всередині циклу порівняйте значення ключа "score" кожного студента зі змінною passing_score.
    if key["score"] >= passing_score:
#Додайте до кожного словника новий ключ "passed":
#Значення має бути True, якщо бал студента є більшим або рівним прохідному.
#Значення має бути False, якщо бал менший.
        key["passed"] = True
    else:
        key["passed"] = False
#Виведіть на екран фінальний список exam_results з доданою інформацією про складання іспиту
print(exam_results)