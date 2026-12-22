from django.test import TestCase
from django.urls import reverse

from accounts.models import User
from .models import Book


class AdminPagesTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_user('boss', password='Passw0rdX', role='admin')
        self.user = User.objects.create_user('reader', password='Passw0rdX')
        self.book = Book.objects.create(
            title='Clean Code', author='Robert C. Martin', isbn='BK-1',
            description='A book about writing readable code.')
        self.data = {'isbn': 'BK-2', 'title': 'Networks', 'author': 'A. Tanenbaum',
                     'category': 'networking', 'description': 'A long enough description here.'}

    def urls(self):
        pk = self.book.pk
        return [reverse('library:manage_books'), reverse('library:book_create'),
                reverse('library:book_edit', args=[pk]), reverse('library:book_delete', args=[pk])]

    def test_guest_redirected_and_user_forbidden(self):
        for url in self.urls():
            self.assertEqual(self.client.get(url).status_code, 302)
        self.client.force_login(self.user)
        for url in self.urls():
            self.assertEqual(self.client.get(url).status_code, 403)
            self.assertEqual(self.client.post(url, self.data).status_code, 403)
        self.assertEqual(Book.objects.count(), 1)

    def test_pages_render(self):
        self.client.force_login(self.admin)
        for url in self.urls():
            self.assertEqual(self.client.get(url).status_code, 200)

    def test_add_ignores_tampered_status(self):
        self.client.force_login(self.admin)
        self.client.post(reverse('library:book_create'),
                         {**self.data, 'status': 'Borrowed', 'borrowed_by': self.user.pk})
        book = Book.objects.get(isbn='BK-2')
        self.assertEqual((book.status, book.borrowed_by, book.added_by),
                         ('Available', None, self.admin))

    def test_server_rejects_bad_data(self):
        self.client.force_login(self.admin)
        bad = {'isbn': 'bk-1', 'title': 'A', 'author': 'R2D2',
               'category': 'nope', 'description': 'short'}
        response = self.client.post(reverse('library:book_create'), bad)
        self.assertEqual(set(response.context['form'].errors), set(bad))
        self.assertEqual(Book.objects.count(), 1)

    def test_edit_keeps_borrower(self):
        Book.objects.filter(pk=self.book.pk).update(status='Borrowed', borrowed_by=self.user)
        self.client.force_login(self.admin)
        self.client.post(reverse('library:book_edit', args=[self.book.pk]),
                         {**self.data, 'status': 'Available'})
        self.book.refresh_from_db()
        self.assertEqual((self.book.title, self.book.status, self.book.borrowed_by),
                         ('Networks', 'Borrowed', self.user))

    def test_safe_delete(self):
        self.client.force_login(self.admin)
        url = reverse('library:book_delete', args=[self.book.pk])
        Book.objects.filter(pk=self.book.pk).update(status='Borrowed')
        self.client.post(url)
        self.assertEqual(Book.objects.count(), 1)
        Book.objects.filter(pk=self.book.pk).update(status='Available')
        self.client.get(url)
        self.assertEqual(Book.objects.count(), 1)
        self.client.post(url)
        self.assertEqual(Book.objects.count(), 0)
