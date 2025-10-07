from .models import Author, Book
from django.db.models import Count

def run():
    a1 = Author.objects.get_or_create(ism="Alisher Navoiy", tugilgan_yil=1441)
    a2 = Author.objects.get_or_create(ism="Abdulla Qodiriy", tugilgan_yil=1894)
    a3 = Author.objects.get_or_create(ism="Chingiz Aytmatov", tugilgan_yil=1928)

    Book.objects.get_or_create(nomi="Xamsa", yil=1483, muallif=a1)
    Book.objects.get_or_create(nomi="Lison ut-Tayr", yil=1499, muallif=a1)
    Book.objects.get_or_create(nomi="Otgan kunlar", yil=1925, muallif=a2)
    Book.objects.get_or_create(nomi="Mehrobdan chayon", yil=1928, muallif=a2)
    Book.objects.get_or_create(nomi="Asrga tatigulik kun", yil=1980, muallif=a3)
    Book.objects.get_or_create(nomi="Jamila", yil=1958, muallif=a3)


def get_all_authors():
    return Author.objects.all()


def get_books_1950():
    return Book.objects.filter(yil=1950)


def get_books_navoiy():
    return Book.objects.filter(muallif="Alisher Navoiy")


def get_book_count():
    return Author.objects.annotate(kitob_soni=Count('kitoblar'))


def update_book_and_author():
    book = Book.objects.filter(nomi="Xamsa").first()
    if book:
        book.nomi = "Xamsa (Toliq nashr)"
        book.save()

    author = Author.objects.filter(ism="Alisher Navoiy").first()
    if author:
        author.tugilgan_yil = 1442
        author.save()

def delete_book_and_author():
    Book.objects.filter(nomi="Jamila").delete()
    Author.objects.filter(ism="Abdulla Qodiriy").delete()