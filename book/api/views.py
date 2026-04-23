from rest_framework.generics import GenericAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView, CreateAPIView
from rest_framework.mixins import ListModelMixin, CreateModelMixin
from book.models import Book, comment
from .serializers import BookSerializer, CommentSerializer


class BookList(ListCreateAPIView):
    queryset=Book.objects.all()
    serializer_class=BookSerializer
    
    
class BookDetail(RetrieveUpdateDestroyAPIView):
    queryset=Book.objects.all()
    serializer_class=BookSerializer
    
class createcomment(CreateAPIView):
    queryset=comment.objects.all()
    serializer_class=CommentSerializer
    
    def perform_create(self, serializer):
        book_id=self.kwargs.get('book_id')
        serializer.save(book_id=book_id)
        
class commentdetail(RetrieveUpdateDestroyAPIView):
    queryset=comment.objects.all()
    serializer_class=CommentSerializer