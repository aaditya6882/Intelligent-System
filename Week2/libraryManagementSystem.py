from abc import ABC, abstractmethod

class LibraryItem(ABC):
    def __init__(self, title, author):
        self.__title = title
        self.__author = author
        self.__is_available = True

    def borrow_item(self):
        if self.__is_available:
            self.__is_available = False
            print(f"'{self.__title}' has been borrowed.")
        else:
            print(f"'{self.__title}' is already borrowed.")

    def return_item(self):
        if self.__is_available:
            print(f"'{self.__title}' is already available.")
        else:
            self.__is_available = True
            print(f"'{self.__title}' has been returned.")

    def is_available(self):
        return self.__is_available

    def get_title(self):
        return self.__title

    def get_author(self):
        return self.__author

    @abstractmethod
    def display_info(self):
        pass

class Book(LibraryItem):
    def __init__(self, title, author, genre):
        super().__init__(title, author)
        self.__genre = genre

    def display_info(self):
        print(f"Book Title: {self.get_title()}, Author: {self.get_author()}, Genre: {self.__genre}")

class Magazine(LibraryItem):
    def __init__(self, title, author, issue_number):
        super().__init__(title, author)
        self.__issue_number = issue_number

    def display_info(self):
        print(
            f"Magazine Title: {self.get_title()}, Author: {self.get_author()}, "
            f"Issue Number: {self.__issue_number}"
        )

if __name__ == "__main__":
    book = Book("1984", "George Orwell", "Dystopian")
    magazine = Magazine("Science Monthly", "Jane Smith", 42)

    book.display_info()
    magazine.display_info()

    book.borrow_item()
    book.borrow_item()
    book.return_item()
