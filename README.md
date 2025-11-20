# Phase 3 Code Challenge: Articles - Without SQLAlchemy

Magazine domain implementation with Author, Article, and Magazine classes.

## Setup

```bash
pipenv install
pipenv shell
```

## Usage

```bash
# Run tests
pytest

# Debug interactively
python lib/debug.py
```

## Classes

- **Author**: name (immutable), articles(), magazines(), add_article(), topic_areas()
- **Magazine**: name/category (mutable), articles(), contributors(), article_titles(), contributing_authors(), top_publisher()
- **Article**: title (immutable), author/magazine (mutable)

All classes include validation and raise exceptions for invalid inputs.