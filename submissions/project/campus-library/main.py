from book import Book
from ebook import EBook
from library import Library

lib = Library("Campus Library")
lib.add(Book("Fluent Python", "Luciano Ramalho", 2))
lib.add(Book("Automate the Boring Stuff", "Al Sweigart", 1))
lib.add(EBook("Python Tricks", "Dan Bader", 5))

print(lib.report())
print(lib.find("Python Tricks").loan_days())
print(lib.find("Unknown"))
