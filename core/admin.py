from django.contrib import admin
from .models import Course, Lesson, Quiz, Question, Option, Attempt, Progress

class OptionInline(admin.TabularInline):
    model = Option
    extra = 1

class QuestionAdmin(admin.ModelAdmin):
    inlines = [OptionInline]

admin.site.register(Course)
admin.site.register(Lesson)
admin.site.register(Quiz)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Option)
admin.site.register(Attempt)
admin.site.register(Progress)
