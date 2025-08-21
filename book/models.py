from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator
from .genres import Genre  # import Genre from genre.py
# Create your models here.

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE, related_name='books')
    isbn = models.CharField('ISBN', max_length=13, unique='true')
    publish_date = models.DateField(blank=True, null=True)
    avg_rating = models.DecimalField(
        max_digits =3,
        decimal_places = 2,
        validators = [MinValueValidator(0), MaxValueValidator(5)],
        default =0
    )
    create_at = models.DateTimeField(auto_now_add='true')
    updated_at= models.DateTimeField(auto_now='true')

    def __str__(self):
        return self.title