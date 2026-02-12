from collections import defaultdict

class Library:
    list_books = []
    def __init__(self):
        self.books = defaultdict(list)

    def add_book(self, author, book):
        self.books[author].append(book)
        self.list_books.append(book)

    def __str__(self):
        return f"Общее количество книг: {len(self.list_books)}, список книг: {self.list_books}"

    def find_by_author(self, author):
        return self.books[author]
        

p1 = Library()

p1.add_book("Orwel", "1984")
p1.add_book("Orwel", "Animal Farm")
p1.add_book("Lev", "War and peace")

print(p1.find_by_author("Lev"))

print(p1)



        
        
        
