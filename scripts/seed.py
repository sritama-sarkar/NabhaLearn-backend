# Usage: python manage.py shell < scripts/seed.py
from django.contrib.auth.models import User
from core.models import Course, Lesson, Quiz, Question, Option

teacher, _ = User.objects.get_or_create(username='teacher')
teacher.set_password('teacher123')
teacher.is_staff = True
teacher.save()

student, _ = User.objects.get_or_create(username='student')
student.set_password('student123')
student.save()

course = Course.objects.create(title='Maths - Fractions', description='Basics of fractions', language='pa', grade='Class-6')
lesson = Lesson.objects.create(course=course, title='Intro to Fractions', video_url='https://samplelib.com/lib/preview/mp4/sample-5s.mp4', duration_sec=5)
quiz = Quiz.objects.create(course=course, title='Quick Check')

from core.models import Question, Option
q1 = Question.objects.create(quiz=quiz, text='1/2 + 1/2 = ?')
Option.objects.create(question=q1, text='1', is_correct=True)
Option.objects.create(question=q1, text='2', is_correct=False)
Option.objects.create(question=q1, text='0', is_correct=False)

print('Seeded: users(teacher/student), course, lesson, quiz.')
