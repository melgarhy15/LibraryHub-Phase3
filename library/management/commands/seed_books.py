from django.core.management.base import BaseCommand

from library.models import Book

BOOKS = [
    ('BK-1001', 'Clean Code', 'Robert Martin', 'programming',
     'A handbook of agile software craftsmanship with practical rules for writing clean, readable, and maintainable code.'),
    ('BK-1002', 'Python Crash Course', 'Eric Matthes', 'programming',
     'A hands-on introduction to Python programming with projects, games, and data visualization for beginners.'),
    ('BK-1003', 'Introduction to Algorithms', 'Thomas Cormen', 'programming',
     'A comprehensive guide to algorithms and data structures, covering sorting, searching, graphs, and dynamic programming.'),
    ('BK-1004', 'The Pragmatic Programmer', 'Andrew Hunt', 'programming',
     'Practical advice for software developers on craftsmanship, automation, testing, and building maintainable systems.'),
    ('BK-1005', 'Computer Networking', 'James Kurose', 'networking',
     'A top-down approach to computer networks, protocols, and the architecture of the modern internet.'),
    ('BK-1006', 'Network Security Essentials', 'William Stallings', 'security',
     'Applications and standards for network security, including cryptography, authentication, and secure communications.'),
    ('BK-1007', 'Hacking The Art of Exploitation', 'Jon Erickson', 'security',
     'An introduction to hacking techniques, programming, networking, and the mindset behind computer security.'),
    ('BK-1008', 'Database System Concepts', 'Abraham Silberschatz', 'database',
     'Fundamentals of database design, SQL, transactions, indexing, and modern database system architecture.'),
    ('BK-1009', 'SQL in Ten Minutes', 'Ben Forta', 'database',
     'A practical, example-driven introduction to writing SQL queries for real-world database tasks.'),
    ('BK-1010', 'Artificial Intelligence A Modern Approach', 'Stuart Russell', 'science',
     'The standard textbook on artificial intelligence, covering search, knowledge, learning, and intelligent agents.'),
    ('BK-1011', 'A Brief History of Time', 'Stephen Hawking', 'science',
     'A journey through cosmology, black holes, and the nature of time and the universe for general readers.'),
    ('BK-1012', 'Sapiens', 'Yuval Noah Harari', 'science',
     'A brief history of humankind, from early hunter-gatherers to modern societies, money, and empires.'),
    ('BK-1013', 'The Great Gatsby', 'Francis Fitzgerald', 'fiction',
     'A classic novel of wealth, ambition, love, and the American dream in the Jazz Age.'),
    ('BK-1014', 'To Kill a Mockingbird', 'Harper Lee', 'fiction',
     'A timeless story of conscience and injustice told through the eyes of a young girl in the American South.'),
]


class Command(BaseCommand):
    help = 'Add sample books to the catalog (safe to run more than once).'

    def handle(self, *args, **options):
        created = 0
        for isbn, title, author, category, description in BOOKS:
            _, was_created = Book.objects.get_or_create(
                isbn=isbn,
                defaults={
                    'title': title,
                    'author': author,
                    'category': category,
                    'description': description,
                },
            )
            created += was_created
        self.stdout.write(self.style.SUCCESS(
            f'Added {created} new books. Total books: {Book.objects.count()}'
        ))
