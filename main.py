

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
    

class EBook(Book):
    def __init__(self, title, author, file_size):
        super().__init__(title, author)
        self.file_size = file_size