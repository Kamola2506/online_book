from django.urls import path
from .views import home, book_list,book_detail, add_book

urlpatterns = [
    path('', home, name='home'),
    path('books/',book_list, name='book_list'),
    path('books/<int:id>/',book_detail, name='book_detail'),
    path('add-book/', add_book, name='add_book')
]