"""Pages 7 and 8: admin book list, add, edit and safe delete."""
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookForm
from .models import Book
from .permissions import admin_required


@admin_required
def manage_books(request):
    books = Book.objects.select_related('borrowed_by').order_by('-created_at', '-pk')
    return render(request, 'library/admin_book_list.html', {'books': books})


@admin_required
def book_create(request):
    form = BookForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        book = form.save(commit=False)
        book.added_by = request.user  # status keeps its default: Available
        book.save()
        messages.success(request, f'"{book.title}" was added.')
        return redirect('library:manage_books')
    return render(request, 'library/book_form.html', {'form': form, 'is_edit': False})


@admin_required
def book_edit(request, pk):
    book = get_object_or_404(Book, pk=pk)
    form = BookForm(request.POST or None, instance=book)
    if request.method == 'POST' and form.is_valid():
        book = form.save(commit=False)
        # Write only the form's columns, so a borrow that happens while the
        # admin is editing is not overwritten with the old status.
        book.save(update_fields=BookForm.Meta.fields)
        messages.success(request, f'"{book.title}" was updated.')
        return redirect('library:manage_books')
    return render(request, 'library/book_form.html', {'form': form, 'is_edit': True})


@admin_required
def book_delete(request, pk):
    """GET shows the confirmation page; only POST deletes."""
    book = get_object_or_404(Book, pk=pk)

    def refuse():
        messages.error(
            request,
            f'"{book.title}" can\'t be deleted because it is currently borrowed. '
            'It must be returned first.',
        )
        return redirect('library:manage_books')

    if book.status == 'Borrowed':
        return refuse()

    if request.method == 'POST':
        title = book.title
        # The status condition protects against a borrow made after the check above.
        deleted, _ = Book.objects.filter(pk=pk, status='Available').delete()
        if not deleted:
            return refuse()
        messages.success(request, f'"{title}" was deleted.')
        return redirect('library:manage_books')

    return render(request, 'library/book_confirm_delete.html', {'book': book})
