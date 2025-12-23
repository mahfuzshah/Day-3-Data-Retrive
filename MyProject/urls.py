
from django.contrib import admin
from django.urls import path
from MyApp.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', Dashboard, name='dashboard'),
    path('student', Student, name='student'),
    path('teacher', Teacher, name='teacher'),
    path('employee', Employee, name='employee'),
]
