
from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'author',
        'isbn',
        'category',
        'status',
        'borrowed_by',
        'borrow_date',
        'available_copies',
        'total_copies',
    )

    list_filter = ('category', 'status')

    search_fields = ('title', 'author', 'isbn')
