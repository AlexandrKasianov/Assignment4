book_profile = {
"title": "Основи програмування",
"author": "Іван Петренко",
"year": 2023,
"publisher_info": {
"name": "Наукова думка",
"city": "Київ"
}
}
#Отримайте назву книги та ім'я її автора
print("Книгу", book_profile["title"], "написав" , book_profile["author"])
#Отримайте назву видавництва з вкладеного словника
print("Видавництво:" , book_profile["publisher_info"]["name"])
#Напишіть код, який виводить інформацію у вигляді речення: Книга"[назва]" автора [автор] була видана у місті [місто].
print("Книгу", book_profile["title"], "автора", book_profile["author"], "була написана у місті", book_profile["publisher_info"]["city"])
#Перевірте, чи є у словнику book_profile ключ "year". Якщо він є, виведітьйого значення, якщо ні — повідомлення "Рік видання невідомий"
try:
    print(book_profile["year"])
except KeyError:
    print("Рік видання невідомий")