from django.db import models

class BookRecord(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    isbn = models.CharField(max_length=13, unique=True)
    published_date = models.DateField()
    genre = models.CharField(max_length=100)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    def clean(self):
        if not self.title:
            raise ValidationError('Title is required.')
        if not self.author:
            raise ValidationError('Author is required.')
        if not self.isbn:
            raise ValidationError('ISBN is required.')
        if not self.published_date:
            raise ValidationError('Published date is required.')
        if not self.genre:
            raise ValidationError('Genre is required.')

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)