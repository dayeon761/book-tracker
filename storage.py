import json
import os
from typing import List, Optional
from models import Book

class Storage:
    """Класс для работы с JSON-хранилищем книг"""
    
    def __init__(self, filename: str = "books.json"):
        self.filename = filename
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """Создаёт файл, если он не существует"""
        if not os.path.exists(self.filename):
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump([], f, ensure_ascii=False, indent=2)
    
    def load_books(self) -> List[Book]:
        """Загружает книги из JSON-файла"""
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return [Book.from_dict(book) for book in data]
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def save_books(self, books: List[Book]):
        """Сохраняет книги в JSON-файл"""
        with open(self.filename, 'w', encoding='utf-8') as f:
            data = [book.to_dict() for book in books]
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def add_book(self, book: Book) -> bool:
        """
        Добавляет книгу, если такой ещё нет.
        Возвращает True, если добавление успешно.
        """
        books = self.load_books()
        
        # Проверка на дубликаты
        if book in books:
            return False
        
        books.append(book)
        self.save_books(books)
        return True
    
    def delete_book(self, index: int) -> bool:
        """
        Удаляет книгу по индексу.
        Возвращает True, если удаление успешно.
        """
        books = self.load_books()
        if 0 <= index < len(books):
            books.pop(index)
            self.save_books(books)
            return True
        return False
    
    def get_book_by_index(self, index: int) -> Optional[Book]:
        """Возвращает книгу по индексу"""
        books = self.load_books()
        if 0 <= index < len(books):
            return books[index]
        return None
EOF