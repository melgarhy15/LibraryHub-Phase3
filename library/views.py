from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .models import Book


def home(request):
    total_books = Book.objects.count()
    available_books = Book.objects.filter(status='Available').count()
    context = {
        'latest_books': Book.objects.order_by('-created_at', '-pk')[:4],
        'total_books': total_books,
        'registered_users': get_user_model().objects.count(),
        'borrowed_books': Book.objects.filter(status='Borrowed').count(),
        'available_percentage': round(available_books * 100 / total_books) if total_books else 0,
    }
    return render(request, 'home.html', context)


def catalog(request):
    books = Book.objects.order_by('-created_at', '-pk')
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '')
    status = request.GET.get('status', '')

    if query:
        books = books.filter(
            Q(title__icontains=query)
            | Q(author__icontains=query)
            | Q(isbn__icontains=query)
            | Q(description__icontains=query)
        )
    if category in dict(Book.CATEGORY_CHOICES):
        books = books.filter(category=category)
    else:
        category = ''
    if status in dict(Book.STATUS_CHOICES):
        books = books.filter(status=status)
    else:
        status = ''

    context = {
        'books': books,
        'query': query,
        'selected_category': category,
        'selected_status': status,
        'categories': Book.CATEGORY_CHOICES,
        'statuses': Book.STATUS_CHOICES,
    }
    # AJAX requests receive only the results partial so JavaScript can
    # update the catalog without reloading the whole page.
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return render(request, 'partials/catalog_results.html', context)
    return render(request, 'catalog.html', context)


def book_details(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'book-details.html', {'book': book})


@login_required
@require_POST
def borrow_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if book.status != 'Available' or book.available_copies < 1:
        messages.error(request, f'"{book.title}" is not available for borrowing.')
        return redirect('library:book_details', pk=book.pk)

    book.status = 'Borrowed'
    book.borrowed_by = request.user
    book.borrow_date = timezone.now()
    book.available_copies = 0
    book.save(update_fields=['status', 'borrowed_by', 'borrow_date', 'available_copies'])
    messages.success(request, f'You borrowed "{book.title}".')
    return redirect('library:my_borrowed')


@login_required
@require_POST
def return_book(request, pk):
    book = get_object_or_404(Book, pk=pk, borrowed_by=request.user, status='Borrowed')
    book.status = 'Available'
    book.borrowed_by = None
    book.borrow_date = None
    book.available_copies = book.total_copies
    book.save(update_fields=['status', 'borrowed_by', 'borrow_date', 'available_copies'])
    messages.success(request, f'"{book.title}" was returned successfully.')
    return redirect('library:my_borrowed')


@login_required
def my_borrowed(request):
    books = Book.objects.filter(
        borrowed_by=request.user,
        status='Borrowed',
    ).order_by('-borrow_date', '-pk')
    return render(request, 'my-borrowed.html', {'books': books})
