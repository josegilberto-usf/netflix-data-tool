from src.models import Movie
import pytest # We will use this tool to run our tests

def test_movie_creation():
    # Test that a valid movie is created correctly
    m = Movie("The Irishman", "Crime", 7.8)
    assert m.title == "The Irishman"
    assert m.rating == 7.8

def test_invalid_rating():
    # Test that an error is raised if the rating is impossible
    # This ensures our 'fail gracefully' rule is working!
    try:
        m = Movie("Broken Movie", "Drama", 99)
    except ValueError as e:
        assert str(e) == "Rating must be between 0 and 10"