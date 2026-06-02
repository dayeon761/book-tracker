from datetime import datetime
from storage import Storage
from stats import calculate_average_rating, get_author_statistics
from models import Book

def print_menu():
    """Выводит меню приложения"""
    print("\n" + "="*40)
    print("📚 Трекер прочитанных книг")
    print("="*40)
    print("1. Добавить книгу")
    print("2. Показать все книги")
    print("3. Показать среднюю оценку")
    print("4. Статистика по авторам")
    print("5. Удалить книгу")
    print("6. Выход")
    print("-"*40)

def add_book_interactive(storage: Storage):
    """Интерактивное добавление книги"""
    print("\n📖 Добавление новой книги")
    
    author = input("Автор: ").strip()
    if not author:
        print("❌ Ошибка: автор не может быть пустым")
        return
    
    title = input("Название: ").strip()
    if not title:
        print("❌ Ошибка: название не может быть пустым")
        return
    
    try:
        rating = int(input("Оценка (1-5): "))
        if not 1 <= rating <= 5:
            print("❌ Ошибка: оценка должна быть от 1 до 5")
            return
    except ValueError:
        print("❌ Ошибка: введите целое число")
        return
    
    date_read = input("Дата прочтения (ГГГГ-ММ-ДД, Enter = сегодня): ").strip()
    if not date_read:
        date_read = datetime.now().strftime("%Y-%m-%d")
    
    try:
        book = Book(author, title, rating, date_read)
        if storage.add_book(book):
            print(f"✅ Книга \"{title}\" добавлена!")
        else:
            print(f"⚠️ Книга \"{title}\" автора {author} уже существует в библиотеке")
    except ValueError as e:
        print(f"❌ Ошибка: {e}")

def show_all_books(storage: Storage):
    """Показывает все книги"""
    books = storage.load_books()
    
    if not books:
        print("\n📭 В библиотеке пока нет книг")
        return
    
    print("\n📚 Список прочитанных книг:")
    print("-"*60)
    for i, book in enumerate(books):
        print(f"{i}. \"{book.title}\" — {book.author}")
        print(f"   Оценка: {book.rating}/5 | Дата: {book.date_read}")
        print("-"*60)

def show_average_rating(storage: Storage):
    """Показывает среднюю оценку"""
    books = storage.load_books()
    avg = calculate_average_rating(books)
    
    if avg == 0:
        print("\n📭 Нет книг для расчёта средней оценки")
    else:
        print(f"\n⭐ Средняя оценка всех книг: {avg}/5")

def show_author_statistics(storage: Storage):
    """Показывает статистику по авторам"""
    books = storage.load_books()
    stats = get_author_statistics(books)
    
    if not stats:
        print("\n📭 Нет данных для статистики")
        return
    
    print("\n👨‍💼 Статистика по авторам:")
    print("-"*50)
    for author, data in stats.items():
        print(f"{author}:")
        print(f"   📖 Книг: {data['total_books']}")
        print(f"   ⭐ Средняя оценка: {data['avg_rating']}")
        print("-"*50)

def delete_book_interactive(storage: Storage):
    """Интерактивное удаление книги"""
    books = storage.load_books()
    
    if not books:
        print("\n📭 Нет книг для удаления")
        return
    
    show_all_books(storage)
    
    try:
        index = int(input("\nВведите номер книги для удаления: "))
        if storage.delete_book(index):
            print("✅ Книга удалена!")
        else:
            print(f"❌ Ошибка: книги с номером {index} не существует")
    except ValueError:
        print("❌ Ошибка: введите целое число")

def main():
    """Основная функция приложения"""
    storage = Storage()
    
    while True:
        print_menu()
        choice = input("Выберите действие (1-6): ").strip()
        
        if choice == "1":
            add_book_interactive(storage)
        elif choice == "2":
            show_all_books(storage)
        elif choice == "3":
            show_average_rating(storage)
        elif choice == "4":
            show_author_statistics(storage)
        elif choice == "5":
            delete_book_interactive(storage)
        elif choice == "6":
            print("\n👋 До свидания! Хорошего дня!")
            break
        else:
            print("❌ Ошибка: выберите пункт от 1 до 6")

if __name__ == "__main__":
    main()
EOF