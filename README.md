# LibraryHub - Phase 3

A Django online library system where readers can browse, search, borrow, and
return books, and administrators can manage the catalog.

## Features

- Home page with library statistics and latest books
- Book catalog with search, category, and availability filters
- AJAX live search and filtering: results update without a full page reload,
  with a normal server-side search fallback if JavaScript is unavailable
- Book details page with borrow and return actions
- User registration, login, and logout
- Django database-backed sessions that end when the browser closes, with an
  optional 30-day "Remember me" checkbox
- My Borrowed Books page for each reader
- Admin dashboard to add, edit, and safely delete books
  (a borrowed book cannot be deleted until it is returned)
- Role-based access: only users with the `admin` role can open the dashboard

## Run Locally

```powershell
git clone https://github.com/melgarhy15/LibraryHub-Phase3.git
cd LibraryHub-Phase3
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_books
python manage.py createsuperuser
python manage.py runserver
```

Then open http://127.0.0.1:8000/

`seed_books` adds 14 sample books and is safe to run more than once.

## Admin Access

1. Create a superuser with `python manage.py createsuperuser`.
2. Open http://127.0.0.1:8000/admin/ and sign in.
3. Open **Users**, choose your account, set **Role** to **Administrator**,
   and save.
4. Sign in on the website with the same account. The **Admin Dashboard**
   link will appear in the navigation bar.

Readers can create their own account from the **Sign Up** page.

## Notes

- The database (`db.sqlite3`) is local to each machine and is not stored in
  GitHub. Books, users, and borrowing records are created locally with the
  commands above.
- Run the automated tests with `python manage.py test`.

## Main Pages

- `/` - Home
- `/catalog/` - Browse and search books
- `/books/<id>/` - Book details
- `/my-borrowed/` - Books borrowed by the signed-in reader
- `/accounts/login/` - Login
- `/accounts/register/` - Sign up
- `/manage/books/` - Admin dashboard
