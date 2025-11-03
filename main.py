

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __repr__(self):
        return f"{self.title} by {self.author}"
    
    def __eq__(self, value):
        if isinstance(value, Book):
            return self.title == value.title and self.author == value.author
        return False
    
book_obj = Book("The Great Gatsby", "F. Scott Fitzgerald")
book_obj1 = Book("War and Peace", "Lev Tolstoy")
print(book_obj)
print(book_obj == book_obj1)