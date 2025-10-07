from django.shortcuts import render

# Create your views here.

from . import services

def index(request):
    services.create_data()

    authors = services.get_all_authors()
    books_after_1950 = services.get_books_1950()
    navoiy_books = services.get_books_navoiy()
    authors_with_count = services.get_book_count()

    context = {
        "authors": authors,
        "books_after_1950": books_after_1950,
        "navoiy_books": navoiy_books,
        "authors_with_count": authors_with_count,
    }

    return render(request, "books/authors.html", context)