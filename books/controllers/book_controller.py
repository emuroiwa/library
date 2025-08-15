from rest_framework.response import Response
from rest_framework import status
from ..services.book_service import BookService

class BookController:
    @staticmethod
    def list_books(request):
        books = BookService.list_books()
        return Response([book.to_dict() for book in books], status=status.HTTP_200_OK)

    @staticmethod
    def get_book(request, book_id):
        book = BookService.get_book(book_id)
        if book:
            return Response(book.to_dict(), status=status.HTTP_200_OK)
        return Response({"error": "Book not found"}, status=status.HTTP_404_NOT_FOUND)

    @staticmethod
    def create_book(request):
        book = BookService.create_book(request.data)
        return Response(book.to_dict(), status=status.HTTP_201_CREATED)

    @staticmethod
    def update_book(request, book_id):
        book = BookService.update_book(book_id, request.data)
        if book:
            return Response(book.to_dict(), status=status.HTTP_200_OK)
        return Response({"error": "Book not found"}, status=status.HTTP_404_NOT_FOUND)

    @staticmethod
    def delete_book(request, book_id):
        success = BookService.delete_book(book_id)
        if success:
            return Response({"message": "Book deleted"}, status=status.HTTP_204_NO_CONTENT)
        return Response({"error": "Book not found"}, status=status.HTTP_404_NOT_FOUND)
