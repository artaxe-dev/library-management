"""This module defines the Library class for managing a collection of books."""
class Library():
    """Manages a collection of books, supporting add, remove, search, and show operations."""
    def __init__(self):
        self.books = []
    def add_book(self, title, author):
        """Adds a book with the given title and author to the books."""
        self.books.append({"title" : title, "author" : author})
    def remove_book(self, title):
        """Removes a book with the given title from books."""
        self.books = [i for i in self.books if i["title"] != title]
    def search_book(self, title):
        """Search a book with the given title from books."""
        res = [i for i in self.books if i["title"] == title]
        if res:
            for i in res:
                print(f'Title : {i["title"]}, Author : {i["author"]}')
            return res
        print('Not found!!!')
        return None
    def show_books(self):
        """Shows all the books in the library."""
        if self.books:
            for i in self.books:
                print(f'Title : {i["title"]}, Author : {i["author"]}')
            return self.books
        print('Empty')
        return None
