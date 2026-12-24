from django.test import TestCase
from django.urls import reverse

from .models import Book


class CatalogAjaxTests(TestCase):
    def setUp(self):
        Book.objects.create(
            title='Clean Code',
            author='Robert C. Martin',
            isbn='BK-1001',
            category='programming',
            description='A book about writing readable and maintainable code.',
        )
        Book.objects.create(
            title='Computer Networks',
            author='Andrew Tanenbaum',
            isbn='BK-1002',
            category='networking',
            description='A book about computer network layers and protocols.',
        )
        self.url = reverse('library:catalog')

    def test_ajax_search_returns_only_results_partial(self):
        response = self.client.get(
            self.url,
            {'q': 'Clean'},
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'partials/catalog_results.html')
        self.assertContains(response, 'Clean Code')
        self.assertNotContains(response, 'Computer Networks')
        self.assertNotContains(response, '<!DOCTYPE html>')

    def test_ajax_filter_returns_matching_category(self):
        response = self.client.get(
            self.url,
            {'category': 'networking'},
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )

        self.assertContains(response, 'Computer Networks')
        self.assertNotContains(response, 'Clean Code')

    def test_normal_search_still_returns_full_page(self):
        response = self.client.get(self.url, {'q': 'Clean'})

        self.assertTemplateUsed(response, 'catalog.html')
        self.assertContains(response, '<!DOCTYPE html>')
        self.assertContains(response, 'Clean Code')
