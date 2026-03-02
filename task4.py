#1.	Напишіть клас "Книга" з властивостями, такими як назва, автор та рік видання. 
# Створіть об'єкт цього класу та виведіть його характеристики.#
class Book:
    def __init__(self, name, author, year):
        self.name = name
        self.author = author
        self.year = year
    
    def print_info(self):
        print(f"The book \"{self.name}\" by {self.author} was published in {self.year}")


my_book = Book(name = "IT", author = "Stephen King", year = 1986)
my_book.print_info()