class Author:
    """Represents an author who can write articles for magazines."""
    
    def __init__(self, name):
        """Initialize an author with a name.
        
        Args:
            name: The author's name (must be a non-empty string)
        """
        self._name = None
        self.name = name
    
    @property
    def name(self):
        """Return the author's name."""
        return self._name
    
    @name.setter
    def name(self, value):
        """Set the author's name with validation.
        
        Args:
            value: The name to set (must be a string longer than 0 characters)
        
        Raises:
            Exception: If name is not a string or is empty
        """
        if not isinstance(value, str):
            raise Exception("Name must be of type str")
        if len(value) == 0:
            raise Exception("Name must be longer than 0 characters")
        if hasattr(self, '_name') and self._name is not None:
            raise Exception("Name cannot be changed after instantiation")
        self._name = value
    
    def articles(self):
        """Return a list of all articles written by this author."""
        return [article for article in Article.all if article.author == self]
    
    def magazines(self):
        """Return a unique list of magazines this author has contributed to."""
        magazines_set = set()
        for article in self.articles():
            magazines_set.add(article.magazine)
        return list(magazines_set)
    
    def add_article(self, magazine, title):
        """Create and return a new article for this author.
        
        Args:
            magazine: The Magazine instance to publish in
            title: The title of the article
        
        Returns:
            The newly created Article instance
        """
        article = Article(self, magazine, title)
        return article
    
    def topic_areas(self):
        """Return a unique list of magazine categories this author has contributed to.
        
        Returns:
            A list of category strings, or None if the author has no articles
        """
        if not self.articles():
            return None
        categories_set = set()
        for magazine in self.magazines():
            categories_set.add(magazine.category)
        return list(categories_set)


class Magazine:
    """Represents a magazine that publishes articles."""
    
    all = []  
    
    def __init__(self, name, category):
        """Initialize a magazine with a name and category.
        
        Args:
            name: The magazine's name (must be 2-16 characters)
            category: The magazine's category (must be a non-empty string)
        """
        self._name = None
        self._category = None
        self.name = name
        self.category = category
        Magazine.all.append(self)
    
    @property
    def name(self):
        """Return the magazine's name."""
        return self._name
    
    @name.setter
    def name(self, value):
        """Set the magazine's name with validation.
        
        Args:
            value: The name to set (must be 2-16 characters)
        
        Raises:
            Exception: If name doesn't meet validation requirements
        """
        if not isinstance(value, str):
            raise Exception("Name must be of type str")
        if not (2 <= len(value) <= 16):
            raise Exception("Name must be between 2 and 16 characters, inclusive")
        self._name = value
    
    @property
    def category(self):
        """Return the magazine's category."""
        return self._category
    
    @category.setter
    def category(self, value):
        """Set the magazine's category with validation.
        
        Args:
            value: The category to set (must be a non-empty string)
        
        Raises:
            Exception: If category doesn't meet validation requirements
        """
        if not isinstance(value, str):
            raise Exception("Category must be of type str")
        if len(value) == 0:
            raise Exception("Category must be longer than 0 characters")
        self._category = value
    
    def articles(self):
        """Return a list of all articles published in this magazine."""
        return [article for article in Article.all if article.magazine == self]
    
    def contributors(self):
        """Return a unique list of authors who have written for this magazine."""
        authors_set = set()
        for article in self.articles():
            authors_set.add(article.author)
        return list(authors_set)
    
    def article_titles(self):
        """Return a list of titles of all articles in this magazine.
        
        Returns:
            A list of title strings, or None if the magazine has no articles
        """
        if not self.articles():
            return None
        return [article.title for article in self.articles()]
    
    def contributing_authors(self):
        """Return a list of authors with more than 2 articles in this magazine.
        
        Returns:
            A list of Author instances, or None if no authors meet the criteria
        """
        author_article_count = {}
        for article in self.articles():
            author = article.author
            author_article_count[author] = author_article_count.get(author, 0) + 1
        
        qualifying_authors = [
            author for author, count in author_article_count.items() if count > 2
        ]
        
        return qualifying_authors if qualifying_authors else None
    
    @classmethod
    def top_publisher(cls):
        """Return the Magazine instance with the most articles.
        
        Returns:
            The Magazine instance with the most articles, or None if no articles exist
        """
        if not Article.all:
            return None
        
        magazine_article_count = {}
        for article in Article.all:
            magazine = article.magazine
            magazine_article_count[magazine] = magazine_article_count.get(magazine, 0) + 1
        
        return max(magazine_article_count.items(), key=lambda x: x[1])[0]


class Article:
    """Represents an article written by an author for a magazine."""
    
    all = []  # Class variable to track all Article instances
    
    def __init__(self, author, magazine, title):
        """Initialize an article with an author, magazine, and title.
        
        Args:
            author: The Author instance who wrote this article
            magazine: The Magazine instance this article is published in
            title: The article's title (must be 5-50 characters)
        """
        self._title = None
        self.author = author
        self.magazine = magazine
        self.title = title
        Article.all.append(self)
    
    @property
    def title(self):
        """Return the article's title."""
        return self._title
    
    @title.setter
    def title(self, value):
        """Set the article's title with validation.
        
        Args:
            value: The title to set (must be 5-50 characters)
        
        Raises:
            Exception: If title doesn't meet validation requirements
        """
        if not isinstance(value, str):
            raise Exception("Title must be of type str")
        if not (5 <= len(value) <= 50):
            raise Exception("Title must be between 5 and 50 characters, inclusive")
        if hasattr(self, '_title') and self._title is not None:
            raise Exception("Title cannot be changed after instantiation")
        self._title = value
    
    @property
    def author(self):
        """Return the article's author."""
        return self._author
    
    @author.setter
    def author(self, value):
        """Set the article's author with validation.
        
        Args:
            value: The Author instance
        
        Raises:
            Exception: If author is not an Author instance
        """
        if not isinstance(value, Author):
            raise Exception("Author must be of type Author")
        self._author = value
    
    @property
    def magazine(self):
        """Return the article's magazine."""
        return self._magazine
    
    @magazine.setter
    def magazine(self, value):
        """Set the article's magazine with validation.
        
        Args:
            value: The Magazine instance
        
        Raises:
            Exception: If magazine is not a Magazine instance
        """
        if not isinstance(value, Magazine):
            raise Exception("Magazine must be of type Magazine")
        self._magazine = value
