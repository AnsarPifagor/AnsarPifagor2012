books = {}

books["Гарри Поттер"] = "Полка 1 ряд 3"
books["Приключения Робинзона"] = "Полка 2 ряд 5"
books["Душечка"] = "Полка 3 ряд 1"

print(books)
print(books.keys())
print(books.values())

del books["Душечка"]

print(books)

for book in books:
    print(book, "-", books[book]) 