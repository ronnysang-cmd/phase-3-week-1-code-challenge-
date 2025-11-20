"""Tests for the Article class."""

import pytest
from app import Author, Article, Magazine


class TestArticle:
    """Test suite for the Article class."""
    
    def setup_method(self):
        """Reset class variables before each test."""
        Article.all = []
        Magazine.all = []
    
    def test_article_initialization(self):
        """Test that an article can be initialized with author, magazine, and title."""
        author = Author("Harper Lee")
        mag = Magazine("Vogue", "Fashion")
        article = Article(author, mag, "Article Title")
        
        assert article.author == author
        assert article.magazine == mag
        assert article.title == "Article Title"
    
    def test_article_title_must_be_string(self):
        """Test that article title must be a string."""
        author = Author("Harper Lee")
        mag = Magazine("Vogue", "Fashion")
        
        with pytest.raises(Exception):
            Article(author, mag, 123)
    
    def test_article_title_must_be_between_5_and_50_characters(self):
        """Test that article title must be 5-50 characters."""
        author = Author("Harper Lee")
        mag = Magazine("Vogue", "Fashion")
       
        with pytest.raises(Exception):
            Article(author, mag, "Hi")
        
        with pytest.raises(Exception):
            Article(author, mag, "a" * 51)
    
    def test_article_title_cannot_change(self):
        """Test that article title is immutable after instantiation."""
        author = Author("Harper Lee")
        mag = Magazine("Vogue", "Fashion")
        article = Article(author, mag, "Original Title")
        
        with pytest.raises(Exception):
            article.title = "New Title"
    
    def test_article_author_can_change(self):
        """Test that article author can be changed after instantiation."""
        author1 = Author("Harper Lee")
        author2 = Author("Jane Austen")
        mag = Magazine("Vogue", "Fashion")
        article = Article(author1, mag, "Article Title")
        
        article.author = author2
        assert article.author == author2
    
    def test_article_author_must_be_author_instance(self):
        """Test that article author must be an Author instance."""
        author = Author("Harper Lee")
        mag = Magazine("Vogue", "Fashion")
        article = Article(author, mag, "Article Title")
        
        with pytest.raises(Exception):
            article.author = "Not an author"
    
    def test_article_magazine_can_change(self):
        """Test that article magazine can be changed after instantiation."""
        author = Author("Harper Lee")
        mag1 = Magazine("Vogue", "Fashion")
        mag2 = Magazine("Nature", "Science")
        article = Article(author, mag1, "Article Title")
        
        article.magazine = mag2
        assert article.magazine == mag2
    
    def test_article_magazine_must_be_magazine_instance(self):
        """Test that article magazine must be a Magazine instance."""
        author = Author("Harper Lee")
        mag = Magazine("Vogue", "Fashion")
        article = Article(author, mag, "Article Title")
        
        with pytest.raises(Exception):
            article.magazine = "Not a magazine"
    
    def test_article_added_to_all_class_variable(self):
        """Test that articles are tracked in Article.all."""
        author = Author("Harper Lee")
        mag = Magazine("Vogue", "Fashion")
        article1 = Article(author, mag, "Article One")
        article2 = Article(author, mag, "Article Two")
        
        assert len(Article.all) == 2
        assert article1 in Article.all
        assert article2 in Article.all
    
    def test_article_title_with_non_string_raises_exception(self):
        """Test that non-string titles raise an exception."""
        author = Author("Harper Lee")
        mag = Magazine("Vogue", "Fashion")
        
        with pytest.raises(Exception) as excinfo:
            Article(author, mag, 123)
        assert "Title must be of type str" in str(excinfo.value)
    
    def test_article_title_too_short_raises_exception(self):
        """Test that titles shorter than 5 characters raise an exception."""
        author = Author("Harper Lee")
        mag = Magazine("Vogue", "Fashion")
        
        with pytest.raises(Exception) as excinfo:
            Article(author, mag, "Hi")
        assert "Title must be between 5 and 50 characters" in str(excinfo.value)
    
    def test_article_title_too_long_raises_exception(self):
        """Test that titles longer than 50 characters raise an exception."""
        author = Author("Harper Lee")
        mag = Magazine("Vogue", "Fashion")
        
        with pytest.raises(Exception) as excinfo:
            Article(author, mag, "a" * 51)
        assert "Title must be between 5 and 50 characters" in str(excinfo.value)
