from django.db import models

# Create your models here.
class Book(models.Model):
    bookname=models.CharField(max_length=100)
    writer=models.CharField(max_length=100)
    discription=models.TextField()
    published_date=models.DateTimeField()
    
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.bookname
    
class comment(models.Model):
    book=models.ForeignKey(Book,on_delete=models.CASCADE, related_name='comments')
    comment_text=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f'{self.book} - {self.comment_text}'