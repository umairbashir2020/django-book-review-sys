# book/genres.py

from django.db import models
GENRE_CHOICES = [
    ('fiction', 'Fiction'),
    ('non_fiction', 'Non-Fiction'),
    ('mystery', 'Mystery'),
    ('thriller', 'Thriller'),
    ('romance', 'Romance'),
    ('sci_fi', 'Science Fiction'),
    ('fantasy', 'Fantasy'),
    ('historical_fiction', 'Historical Fiction'),
    ('horror', 'Horror'),
    ('biography', 'Biography'),
    ('autobiography', 'Autobiography'),
    ('self_help', 'Self-Help'),
    ('business', 'Business'),
    ('poetry', 'Poetry'),
    ('drama', 'Drama'),
    ('adventure', 'Adventure'),
    ('young_adult', 'Young Adult'),
    ('children', 'Children’s'),
    ('graphic_novel', 'Graphic Novel / Comic'),
    ('religious', 'Religious / Spiritual'),
    ('science', 'Science'),
    ('technology', 'Technology'),
    ('travel', 'Travel'),
    ('health', 'Health & Wellness'),
    ('cooking', 'Cooking / Food'),
    ('art', 'Art & Photography'),
    ('other', 'Other'),
]


class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name