from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Student
import os

from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'age', 'group', 'clubs', 'photo']
        widgets = {
            'clubs': forms.CheckboxSelectMultiple(),  # отображение клубов в виде чекбоксов
        }


class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]
        labels = {
            "username": "Имя пользователя",
            "email": "Email",
            "password1": "Пароль",
            "password2": "Подтвердите пароль",
        }
        help_texts = {
            "username": None,
            "password1": None,
            "password2": None,
            "email": None,
        }
        widgets = {
            "username": forms.TextInput(attrs={
                "placeholder": "Имя пользователя",
                "class": "form-input"
            }),
            "email": forms.EmailInput(attrs={
                "placeholder": "Email",
                "class": "form-input"
            }),
            # password widgets переопределим в __init__
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # убираем help_text у полей пароля, если остался
        self.fields['password1'].help_text = None
        self.fields['password2'].help_text = None

        # задаём атрибуты для password полей (placeholder, class)
        self.fields['password1'].widget.attrs.update({
            'placeholder': 'Пароль',
            'class': 'form-input',
        })
        self.fields['password2'].widget.attrs.update({
            'placeholder': 'Подтвердите пароль',
            'class': 'form-input',
        })


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'age', 'group', 'photo']

    def clean_photo(self):
        photo = self.cleaned_data.get('photo')
        if not photo:
            return photo

        # проверяем расширение
        ext = os.path.splitext(photo.name)[1].lower()
        allowed_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.webp']
        if ext not in allowed_extensions:
            raise forms.ValidationError('Разрешены только файлы JPG, PNG, GIF, WEBP.')

        # проверяем размер (до 5 МБ)
        if photo.size > 5 * 1024 * 1024:
            raise forms.ValidationError('Размер файла не должен превышать 5 МБ.')

        return photo
