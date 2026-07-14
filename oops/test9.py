class Book():
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        
    def __str__(self):
        return f"{self.title} by {self.author}, pages:({self.pages})"
    
book1 = Book("Harry Potter", "J.K. Rowling", 309)
book2 = Book("The Monk was sold his Ferrari", "Robin Sharma", 198)
book3 = Book("The Adventures of Tom Sawyer", "Mark Twain", 274)

# print(book1)


class Library():
    def __init__(self, name):
        self.name = name
        self.books_list = []
        
    def add_books(self, book):
        self.books_list.append(book)
        print(f"The book: {book.title} added in {self.name} library.")
        
    
    def longest_books(self):
        most_pages = 0
        for book in self.books_list:
            if book.pages > most_pages:
                most_pages = book.pages
        return f"The longest Books have: {most_pages} pages."
        
        
    def __str__(self):
        all_books_names = ""
        for book in self.books_list:
            all_books_names += book.title + ","
        return f"Total Books: {len(self.books_list)} in {self.name} Library. All Books: {all_books_names}"
        
        
new_library = Library("ABC")
new_library.add_books(book1)
new_library.add_books(book2)
new_library.add_books(book3)
print(new_library.longest_books())
print(new_library)







