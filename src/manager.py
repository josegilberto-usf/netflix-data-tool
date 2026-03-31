import csv  # <--- Make sure this is at the very top!

from src.models import Movie

class LibraryManager:
    def __init__(self):
        self.movies = []

    def add_movie_safe(self, title, genre, rating):
        try:
            new_movie = Movie(title, genre, float(rating))
            self.movies.append(new_movie)
            return True
        except (ValueError, TypeError):
            return False

    def find_by_genre(self, genre_name):
        return [m for m in self.movies if genre_name.lower() in m.genre.lower()]

    def get_genre_counts(self):
        counts = {}
        for movie in self.movies:
            individual_genres = [g.strip() for g in movie.genre.split(',')]
            for g in individual_genres:
                counts[g] = counts.get(g, 0) + 1
        return dict(sorted(counts.items(), key=lambda item: item[1], reverse=True))

    def export_genre_report(self, output_path):
        """
        Takes our genre counts and saves them to a CSV.
        """
        stats = self.get_genre_counts()
        
        with open(output_path, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['Genre', 'Count'])
            for genre, count in stats.items():
                writer.writerow([genre, count])
        
        print(f"Report saved to {output_path}!")