'''
Entry point for the library management program.
Displays an interactive menu to add, remove, search, and show books.
'''
from mylibrary.library import Library
if __name__ == "__main__":
    lib = Library()
    while True:
        inp = int(input('Choose:\n\t1.Add a book\n\t2.Remove a book' \
        '\n\t3.Search a book\n\t4.Show all books\n\nEnter your choice : '))
        if inp == 1:
            print('Please Enter The Book Title And Author')
            tit = input('Title : ')
            auth = input('Author : ')
            lib.add_book(tit, auth)
        elif inp == 2:
            rem = input('Please Enter The Book Title\n=> ')
            lib.remove_book(rem)
        elif inp == 3:
            sea = input('Please Enter The Book Title\n=> ')
            lib.search_book(sea)
        elif inp == 4:
            lib.show_books()
        elif inp == 0:
            break
        else:
            print('Enter The Number Beetwin 0 - 4')
