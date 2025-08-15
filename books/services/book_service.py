from ..repositories.book_repository import BookRepository

class BookService:
    @staticmethod
    def list_books():
        return BookRepository.get_all_books()

    @staticmethod
    def get_book(book_id):
        return BookRepository.get_book_by_id(book_id)

    @staticmethod
    def create_book(data):
        return BookRepository.create_book(data)

    @staticmethod
    def update_book(book_id, data):
        book = BookRepository.get_book_by_id(book_id)
        if book:
            return BookRepository.update_book(book, data)
        return None

    @staticmethod
    def delete_book(book_id):
        book = BookRepository.get_book_by_id(book_id)
        if book:
            BookRepository.delete_book(book)
            return True
        return False
