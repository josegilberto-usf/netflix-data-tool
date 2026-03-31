import csv
from src.models import Movie
from src.manager import LibraryManager

def load_netflix_data(file_path):
    manager = LibraryManager()
    
    with open(file_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            # NEW LOGIC: We'll try to find a number, 
            # but if it's text (like PG-13), we'll just use 0.0
            raw_rating = row['rating']
            
            try:
                numeric_rating = float(raw_rating)
            except (ValueError, TypeError):
                # It's not a number! Let's just default to 0.0 
                # so we don't lose the movie.
                numeric_rating = 0.0
            
            manager.add_movie_safe(
                title=row['title'],
                genre=row['listed_in'],
                rating=numeric_rating
            )
            
    return manager