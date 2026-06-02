from dataclasses import dataclass
from datetime import datetime
from typing import Dict, Any

@dataclass
class Book:
    """Класс, представляющий книгу"""
    author: str
    title: str
    rating: int
    date_read: str
    
    def __post_init__(self):
        """Валидация данных"""
        if not self.author or not isinstance(self.author, str):
            raise ValueError("Автор должен быть непустой строкой")
        if not self.title or not isinstance(self.title, str):
            raise ValueError("Название должно быть непустой строкой")
        if not 1 <= self.rating <= 5:
            raise ValueError("Оценка должна быть целым числом от 1 до 5")
    
    def to_dict(self) -> Dict[str, Any]:
        """Преобразует книгу в словарь для JSON"""
        return {
            "author": self.author,
            "title": self.title,
            "rating": self.rating,
            "date_read": self.date_read
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Book':
        """Создаёт книгу из словаря"""
        return cls(
            author=data["author"],
            title=data["title"],
            rating=data["rating"],
            date_read=data["date_read"]
        )
    
    def __eq__(self, other):
        """Для проверки дубликатов"""
        if not isinstance(other, Book):
            return False
        return self.author.lower() == other.author.lower() and self.title.lower() == other.title.lower()
EOF