from django.urls import path
from .controllers.book_controller import BookController

urlpatterns = [
    path('books/', BookController.list_books, name='list_books'),
    path('books/<int:book_id>/', BookController.get_book, name='get_book'),
    path('books/create/', BookController.create_book, name='create_book'),
    path('books/<int:book_id>/update/', BookController.update_book, name='update_book'),
    path('books/<int:book_id>/delete/', BookController.delete_book, name='delete_book'),
]
