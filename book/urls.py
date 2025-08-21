from django.urls import path
from book import views
urlpatterns = [
    path('',views.home, name='home'),
    path('books/create/', views.book_create, name='book_create'),
    path('books/list/', views.book_list, name='book_list'),
    path('books/book-detail/<int:pk>', views.book_detail, name='book_detail'),
    path('books/book-update/<int:pk>', views.book_update, name='book_update'),
    path('books/book-delete/<int:pk>', views.book_delete, name='book_delete'),
]
