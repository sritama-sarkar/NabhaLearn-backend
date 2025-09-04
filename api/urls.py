from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    CourseViewSet, LessonViewSet, QuizViewSet,
    AttemptViewSet, ProgressViewSet, LoginView
)

router = DefaultRouter()
router.register(r'courses', CourseViewSet)
router.register(r'lessons', LessonViewSet)
router.register(r'quizzes', QuizViewSet)
router.register(r'attempts', AttemptViewSet, basename='attempts')
router.register(r'progress', ProgressViewSet, basename='progress')

urlpatterns = [
    path('auth/login/', LoginView.as_view(), name='token_obtain_pair'),
    path('', include(router.urls)),
]
