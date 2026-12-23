from django.urls import path

from . import admin_views, views

app_name = 'library'

urlpatterns = [
    path('', views.home, name='home'),
    path('catalog/', views.catalog, name='catalog'),
    path('books/<int:pk>/', views.book_details, name='book_details'),
    path('books/<int:pk>/borrow/', views.borrow_book, name='borrow_book'),
    path('books/<int:pk>/return/', views.return_book, name='return_book'),
    path('my-borrowed/', views.my_borrowed, name='my_borrowed'),

    # Admin pages (7, 8)
    path('manage/books/', admin_views.manage_books, name='manage_books'),
    path('manage/books/new/', admin_views.book_create, name='book_create'),
    path('manage/books/<int:pk>/edit/', admin_views.book_edit, name='book_edit'),
    path('manage/books/<int:pk>/delete/', admin_views.book_delete, name='book_delete'),
]
