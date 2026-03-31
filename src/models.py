class Movie:
    """
    A blueprint for a Netflix media item.
    """
    def __init__(self, title, genre, rating):
        # We use 'self' to tell Python to attach these details 
        # specifically to the movie we are currently making.
        self.title = title
        self.genre = genre
        
        # Validation: Netflix wouldn't allow a 50-star rating.
        if not (0 <= rating <= 10):
            raise ValueError("Rating must be between 0 and 10")
            
        self.rating = rating

    def __repr__(self):
        # This tells Python how to 'print' the movie so it looks nice in our logs
        return f"Movie(title='{self.title}', genre='{self.genre}', rating={self.rating})"