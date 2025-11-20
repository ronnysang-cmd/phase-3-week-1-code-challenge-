#!/usr/bin/env python3
"""Debug script for testing the Article, Author, and Magazine classes."""

import sys
import os

# Add the parent directory to the path so we can import from app.py
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import Author, Article, Magazine

# Create some sample instances for testing
if __name__ == "__main__":
    # Create authors
    author1 = Author("Harper Lee")
    author2 = Author("Mark Twain")
    author3 = Author("Jane Austen")
    
    # Create magazines
    mag1 = Magazine("Vogue", "Fashion")
    mag2 = Magazine("Science Today", "Science")
    mag3 = Magazine("Tech Weekly", "Technology")
    
    # Create articles
    article1 = Article(author1, mag1, "Fashion Trends in 2024")
    article2 = Article(author1, mag2, "The Evolution of Science Publishing")
    article3 = Article(author2, mag1, "Classic Literature in Modern Times")
    article4 = Article(author2, mag3, "Programming Best Practices")
    article5 = Article(author3, mag2, "Understanding Quantum Mechanics")
    
    # Test methods
    print("=== Testing Author Methods ===")
    print(f"Author 1 name: {author1.name}")
    print(f"Author 1 articles: {len(author1.articles())}")
    print(f"Author 1 magazines: {author1.magazines()}")
    print(f"Author 1 topic areas: {author1.topic_areas()}")
    
    print("\n=== Testing Magazine Methods ===")
    print(f"Magazine 1 name: {mag1.name}")
    print(f"Magazine 1 category: {mag1.category}")
    print(f"Magazine 1 articles count: {len(mag1.articles())}")
    print(f"Magazine 1 contributors: {mag1.contributors()}")
    print(f"Magazine 1 article titles: {mag1.article_titles()}")
    
    print("\n=== Testing Article Methods ===")
    print(f"Article 1 title: {article1.title}")
    print(f"Article 1 author: {article1.author.name}")
    print(f"Article 1 magazine: {article1.magazine.name}")
    
    print("\n=== Testing Aggregate Methods ===")
    print(f"Top publisher: {Magazine.top_publisher().name if Magazine.top_publisher() else 'None'}")
    
    # Test adding articles
    print("\n=== Testing add_article Method ===")
    new_article = author1.add_article(mag3, "Future of Fashion Technology")
    print(f"New article created: {new_article.title} by {new_article.author.name}")
    
    print("\n=== Complete! ===")
    print("You can now test the classes interactively in the Python REPL.")
