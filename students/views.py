from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import StudentForm
from .models import Student
from .forms import CustomUserCreationForm

from django.contrib.auth.decorators import login_required

@login_required
def profile(request):
    return render(request, 'students/profile.html')


# === Регистрация пользователя ===
def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Регистрация прошла успешно. Войдите, пожалуйста.')
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'students/register.html', {'form': form})



# === Главная страница ===
def index(request):
    return render(request, 'students/index.html')


# === Список студентов (только для авторизованных) ===
@login_required
def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})


# === Детали студента ===
@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'students/student_detail.html', {'student': student})


# === Создание нового студента ===
@login_required
def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Студент успешно добавлен!')
            form.save_m2m()  # важно! сохраняет клубы
            return redirect('student_list')
        else:
            messages.error(request, 'Ошибка при добавлении студента.')
    else:
        form = StudentForm()
    return render(request, 'students/student_form.html', {'form': form})


# === Редактирование данных студента ===
@login_required
def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Данные студента обновлены!')
            return redirect('student_detail', pk=student.pk)
        else:
            messages.error(request, 'Ошибка при редактировании данных.')
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/student_form.html', {'form': form, 'student': student})


# === Удаление студента ===
@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        messages.success(request, 'Студент успешно удалён.')
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})
