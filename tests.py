import pytest
from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.books_genre) == 2


    def test_initial_state_is_empty(self):
        collector = BooksCollector()

        assert collector.books_genre == {}
        assert collector.favorites == []


    def test_add_new_book_add_empty_book(self):
        collector = BooksCollector()
        collector.add_new_book('')

        assert collector.books_genre == {}


    def test_add_new_book_add_book_that_already_in_books_genre(self):
        collector = BooksCollector()
        collector.add_new_book('War and Peace')
        collector.add_new_book('War and Peace')

        assert len(collector.get_books_genre()) == 1


    def test_set_book_genre_genre_is_in_genre_list(self):
        collector = BooksCollector()
        collector.add_new_book('Тёмная башня')
        collector.set_book_genre('Тёмная башня', 'Фантастика')

        assert collector.books_genre == {'Тёмная башня': 'Фантастика'}


    def test_set_book_genre_genre_is_not_in_genre_list(self):
        collector = BooksCollector()
        collector.add_new_book('The catcher in the rye')
        collector.set_book_genre('The catcher in the rye', 'Novel')

        assert collector.books_genre == {'The catcher in the rye': ''}


    @pytest.mark.parametrize(
        'book', [
            {'name': 'Гарри поттер и узник Азкабана', 'genre': 'Фантастика'},
            {'name': 'Оно', 'genre': 'Ужасы'},
            {'name': 'Вторая жизнь Уве', 'genre': 'Комедии'}
            ]
    )
    def test_get_book_genre_return_genre_from_list(self, book):
        collector = BooksCollector()
        collector.add_new_book(book['name'])
        collector.set_book_genre(book['name'], book['genre'])
        genre = collector.get_book_genre(book['name'])

        assert genre == book['genre']


    def test_get_books_with_specific_genre_in_books_genre(self):
        collector = BooksCollector()
        books = ['Сильмариллион', 'Властелин колец']
        for book in books:
            collector.add_new_book(book)
            collector.set_book_genre(book, 'Фантастика')

        books_with_specific_genre = collector.get_books_with_specific_genre('Фантастика')

        assert books_with_specific_genre == ['Сильмариллион', 'Властелин колец']


    def test_get_books_genre_return_correct_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Hobbit')
        collector.set_book_genre('Hobbit', 'Фантастика')

        assert collector.get_books_genre() == {'Hobbit': 'Фантастика'}


    def test_get_books_for_children_book_without_rating(self):
        collector = BooksCollector()
        books = ['Hobbit']
        for book in books:
            collector.add_new_book(book)
            collector.set_book_genre(book, 'Фантастика')

        books_with_rating = collector.get_books_for_children()

        assert books_with_rating == ['Hobbit']


    def test_get_books_for_children_book_with_rating(self):
        collector = BooksCollector()
        books = ['Оно']
        for book in books:
            collector.add_new_book(book)
            collector.set_book_genre(book, 'Ужасы')

        books_with_rating = collector.get_books_for_children()

        assert books_with_rating == []


    def test_add_book_in_favorites_book_added_successfully(self):
        collector = BooksCollector()
        collector.add_new_book('Dune')
        collector.set_book_genre('Dune', 'Фантастика')
        collector.add_book_in_favorites('Dune')

        assert collector.favorites == ['Dune']


    def test_delete_book_from_favorites_book_deleted_successfully(self):
        collector = BooksCollector()
        collector.add_new_book('Dune')
        collector.set_book_genre('Dune', 'Фантастика')
        collector.add_book_in_favorites('Dune')
        collector.delete_book_from_favorites('Dune')

        assert len(collector.favorites) == 0


    def test_get_list_of_favorites_books_list_is_not_empty(self):
        collector = BooksCollector()
        collector.add_new_book('Dune')
        collector.set_book_genre('Dune', 'Фантастика')
        collector.add_book_in_favorites('Dune')

        favorites = collector.get_list_of_favorites_books()

        assert favorites == ['Dune']
