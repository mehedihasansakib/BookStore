from django.urls import path
from . import views

urlpatterns = [
    path('',views.BookList.as_view(), name='book_list'),
    path('detail/<int:pk>/',views.BookDetail.as_view(), name='book_detail'),
    path('books/<int:book_id>/add_comment/', views.createcomment.as_view(), name='add_comment'),
    path('comments/<int:pk>/', views.commentdetail.as_view(), name='comment_detail'),
    
]
