"""Tests for the Author class."""

import pytest
from app import Author, Article, Magazine


class TestAuthor:
    """Test suite for the Author class."""
    
    def setup_method(self):
        """Reset class variables before each test."""
        Article.all = []
        Magazine.all = []
    
    def test_author_initialization(self):
        """Test that an author can be initialized with a name."""
        author = Author("Harper Lee")
        assert author.name == "Harper Lee"
    
    def test_author_name_must_be_string(self):
        """Test that author name must be a string."""
        with pytest.raises(Exception):
            Author(123)
    
    def test_author_name_must_not_be_empty(self):
        """Test that author name cannot be empty."""
        with pytest.raises(Exception):
            Author("")
    
    def test_author_name_cannot_change(self):
        """Test that author name is immutable after instantiation."""
        author = Author("Harper Lee")
        with pytest.raises(Exception):
            author.name = "Jane Austen"
    
    def test_author_articles(self):
        """Test that author.articles() returns all articles by the author."""
        author = Author("Harper Lee")
        mag = Magazine("Vogue", "Fashion")
        article1 = Article(author, mag, "Article One")
        article2 = Article(author, mag, "Article Two")
        
        assert len(author.articles()) == 2
        assert article1 in author.articles()
        assert article2 in author.articles()
    
    def test_author_magazines(self):
        """Test that author.magazines() returns unique magazines."""
        author = Author("Harper Lee")
        mag1 = Magazine("Vogue", "Fashion")
        mag2 = Magazine("Nature", "Science")
        
        Article(author, mag1, "Fashion Article")
        Article(author, mag2, "Science Article")
        Article(author, mag1, "Another Fashion")
        
        magazines = author.magazines()
        assert len(magazines) == 2
        assert mag1 in magazines
        assert mag2 in magazines
    
    def test_author_add_article(self):
        """Test that author.add_article() creates a new article."""
        author = Author("Harper Lee")
        mag = Magazine("Vogue", "Fashion")
        
        article = author.add_article(mag, "New Article Title")
        
        assert isinstance(article, Article)
        assert article.author == author
        assert article.magazine == mag
        assert article.title == "New Article Title"
        assert article in author.articles()
    
    def test_author_topic_areas(self):
        """Test that author.topic_areas() returns unique magazine categories."""
        author = Author("Harper Lee")
        mag1 = Magazine("Vogue", "Fashion")
        mag2 = Magazine("Nature", "Science")
        mag3 = Magazine("Tech Weekly", "Science")
        
        Article(author, mag1, "Fashion Article")
        Article(author, mag2, "Science Article 1")
        Article(author, mag3, "Science Article 2")
        
        topics = author.topic_areas()
        assert len(topics) == 2
        assert "Fashion" in topics
        assert "Science" in topics
    
    def test_author_topic_areas_returns_none_if_no_articles(self):
        """Test that author.topic_areas() returns None if author has no articles."""
        author = Author("Harper Lee")
        assert author.topic_areas() is None
    
    # Bonus: Test exceptions for invalid inputs
    def test_author_name_with_non_string_raises_exception(self):
        """Test that non-string names raise an exception."""
        with pytest.raises(Exception) as excinfo:
            Author(None)
        assert "Name must be of type str" in str(excinfo.value)
    
    def test_author_empty_name_raises_exception(self):
        """Test that empty string names raise an exception."""
        with pytest.raises(Exception) as excinfo:
            Author("")
        assert "Name must be longer than 0 characters" in str(excinfo.value)
