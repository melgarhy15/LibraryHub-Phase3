from django.urls import path

from . import admin_views

app_name = 'library'

urlpatterns = [
    # Admin pages (7, 8)
    path('manage/books/', admin_views.manage_books, name='manage_books'),
    path('manage/books/new/', admin_views.book_create, name='book_create'),
    path('manage/books/<int:pk>/edit/', admin_views.book_edit, name='book_edit'),
    path('manage/books/<int:pk>/delete/', admin_views.book_delete, name='book_delete'),
    # مسارات الصفحة الرئيسية والكتب هتتحط هنا
]