from django.urls import path
from .views import (CourseApiView , CourseRetrieveApiView ,  StudentApiView , StudentRetrieveApiView ,
CommentApiView , CommentRetrieveApi)

urlpatterns = [
    path('courses/' , CourseApiView.as_view()),
    path('courses/<int:pk>/' , CourseRetrieveApiView.as_view()),
    path('students/' , StudentApiView.as_view()),
    path('students/<int:pk>' , StudentRetrieveApiView.as_view()),
    path('students/<int:student_id>/comments/', CommentApiView.as_view()),
    path('students/<int:student_id>/comments/<int:pk>/', CommentRetrieveApi.as_view()),
]

