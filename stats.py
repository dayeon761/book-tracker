from typing import List
from models import Book

def calculate_average_rating(books: List[Book]) -> float:
    """
    Рассчитывает среднюю оценку всех книг
    """
    if not books:
        return 0.0
    total = sum(book.rating for book in books)
    return round(total / len(books), 2)

def get_author_statistics(books: List[Book]) -> dict:
    """
    Возвращает статистику по авторам:
    - количество книг
    - средняя оценка
    """
    if not books:
        return {}
    
    stats = {}
    for book in books:
        if book.author not in stats:
            stats[book.author] = {
                "total_books": 0,
                "total_rating": 0,
                "avg_rating": 0.0
            }
        stats[book.author]["total_books"] += 1
        stats[book.author]["total_rating"] += book.rating
    
    # Рассчитываем среднюю оценку для каждого автора
    for author in stats:
        stats[author]["avg_rating"] = round(
            stats[author]["total_rating"] / stats[author]["total_books"], 2
        )
    
    return stats
EOF