from rest_framework import serializers
from book.models import Book, comment

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model=comment
        fields='__all__'
        

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model=Book
        fields='__all__'
        
    comments=CommentSerializer(many=True, read_only=True)
    
        
        
        