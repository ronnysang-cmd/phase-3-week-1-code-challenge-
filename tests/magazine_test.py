"""Tests for the Magazine class."""

import pytest
from app import Author, Article, Magazine


class TestMagazine:
    """Test suite for the Magazine class."""
    
    def setup_method(self):
        """Reset class variables before each test."""
        Article.all = []
        Magazine.all = []
    
    def test_magazine_initialization(self):
        """Test that a magazine can be initialized with name and category."""
        mag = Magazine("Vogue", "Fashion")
        assert mag.name == "Vogue"
        assert mag.category == "Fashion"
    
    def test_magazine_name_must_be_string(self):
        """Test that magazine name must be a string."""
        with pytest.raises(Exception):
            Magazine(123, "Fashion")
    
    def test_magazine_name_must_be_between_2_and_16_characters(self):
        """Test that magazine name must be 2-16 characters."""
        # Too short
        with pytest.raises(Exception):
            Magazine("A", "Fashion")
        
        # Too long
        with pytest.raises(Exception):
            Magazine("a" * 17, "Fashion")
    
    def test_magazine_name_can_change(self):
        """Test that magazine name can be changed after instantiation."""
        mag = Magazine("Vogue", "Fashion")
        mag.name = "Harper's"
        assert mag.name == "Harper's"
    
    def test_magazine_category_must_be_string(self):
        """Test that magazine category must be a string."""
        with pytest.raises(Exception):
            Magazine("Vogue", 123)
    
    def test_magazine_category_must_not_be_empty(self):
        """Test that magazine category cannot be empty."""
        with pytest.raises(Exception):
            Magazine("Vogue", "")
    
    def test_magazine_category_can_change(self):
        """Test that magazine category can be changed after instantiation."""
        mag = Magazine("Vogue", "Fashion")
        mag.category = "Lifestyle"
        assert mag.category == "Lifestyle"
    
    def test_magazine_articles(self):
        """Test that magazine.articles() returns all articles in the magazine."""
        mag = Magazine("Vogue", "Fashion")
        author = Author("Harper Lee")
        
        article1 = Article(author, mag, "Article One")
        article2 = Article(author, mag, "Article Two")
        
        assert len(mag.articles()) == 2
        assert article1 in mag.articles()
        assert article2 in mag.articles()
    
    def test_magazine_contributors(self):
        """Test that magazine.contributors() returns unique authors."""
        mag = Magazine("Vogue", "Fashion")
        author1 = Author("Harper Lee")
        author2 = Author("Jane Austen")
        
        Article(author1, mag, "Article One")
        Article(author2, mag, "Article Two")
        Article(author1, mag, "Article Three")
        
        contributors = mag.contributors()
        assert len(contributors) == 2
        assert author1 in contributors
        assert author2 in contributors
    
    def test_magazine_article_titles(self):
        """Test that magazine.article_titles() returns all article titles."""
        mag = Magazine("Vogue", "Fashion")
        author = Author("Harper Lee")
        
        Article(author, mag, "First Article")
        Article(author, mag, "Second Article")
        
        titles = mag.article_titles()
        assert len(titles) == 2
        assert "First Article" in titles
        assert "Second Article" in titles
    
    def test_magazine_article_titles_returns_none_if_no_articles(self):
        """Test that magazine.article_titles() returns None if no articles."""
        mag = Magazine("Vogue", "Fashion")
        assert mag.article_titles() is None
    
    def test_magazine_contributing_authors(self):
        """Test that contributing_authors() returns authors with 2+ articles."""
        mag = Magazine("Vogue", "Fashion")
        author1 = Author("Harper Lee")
        author2 = Author("Jane Austen")
        author3 = Author("Mark Twain")
        
        Article(author1, mag, "Article 1")
        Article(author1, mag, "Article 2")
        Article(author1, mag, "Article 3")
        
        Article(author2, mag, "Article 4")
        Article(author2, mag, "Article 5")
        
        Article(author3, mag, "Article 6")
        
        contributing = mag.contributing_authors()
        assert author1 in contributing
        assert author2 not in contributing
        assert author3 not in contributing
    
    def test_magazine_contributing_authors_returns_none_if_none_qualify(self):
        """Test that contributing_authors() returns None if no authors qualify."""
        mag = Magazine("Vogue", "Fashion")
        author = Author("Harper Lee")
        
        Article(author, mag, "Article 1")
        
        assert mag.contributing_authors() is None
    
    def test_magazine_top_publisher(self):
        """Test that top_publisher() returns magazine with most articles."""
        mag1 = Magazine("Vogue", "Fashion")
        mag2 = Magazine("Nature", "Science")
        mag3 = Magazine("Tech", "Tech")
        
        author = Author("Harper Lee")
        
        Article(author, mag1, "Article 1")
        Article(author, mag1, "Article 2")
        Article(author, mag1, "Article 3")
        
        Article(author, mag2, "Article 4")
        Article(author, mag2, "Article 5")
        
        Article(author, mag3, "Article 6")
        
        top = Magazine.top_publisher()
        assert top == mag1
    
    def test_magazine_top_publisher_returns_none_if_no_articles(self):
        """Test that top_publisher() returns None if no articles exist."""
        assert Magazine.top_publisher() is None
    
    def test_magazine_added_to_all_class_variable(self):
        """Test that magazines are tracked in Magazine.all."""
        mag1 = Magazine("Vogue", "Fashion")
        mag2 = Magazine("Nature", "Science")
        
        assert len(Magazine.all) == 2
        assert mag1 in Magazine.all
        assert mag2 in Magazine.all
    
    # Bonus: Test exceptions for invalid inputs
    def test_magazine_name_with_non_string_raises_exception(self):
        """Test that non-string names raise an exception."""
        with pytest.raises(Exception) as excinfo:
            Magazine(123, "Fashion")
        assert "Name must be of type str" in str(excinfo.value)
    
    def test_magazine_name_too_short_raises_exception(self):
        """Test that names shorter than 2 characters raise an exception."""
        with pytest.raises(Exception) as excinfo:
            Magazine("A", "Fashion")
        assert "Name must be between 2 and 16 characters" in str(excinfo.value)
    
    def test_magazine_name_too_long_raises_exception(self):
        """Test that names longer than 16 characters raise an exception."""
        with pytest.raises(Exception) as excinfo:
            Magazine("a" * 17, "Fashion")
        assert "Name must be between 2 and 16 characters" in str(excinfo.value)
    
    def test_magazine_category_with_non_string_raises_exception(self):
        """Test that non-string categories raise an exception."""
        with pytest.raises(Exception) as excinfo:
            Magazine("Vogue", 123)
        assert "Category must be of type str" in str(excinfo.value)
    
    def test_magazine_category_empty_raises_exception(self):
        """Test that empty categories raise an exception."""
        with pytest.raises(Exception) as excinfo:
            Magazine("Vogue", "")
        assert "Category must be longer than 0 characters" in str(excinfo.value)
