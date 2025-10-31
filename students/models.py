from django.db import models

# === Группа ===
class Group(models.Model):
    name = models.CharField(max_length=50, verbose_name="Название группы")
    course = models.PositiveIntegerField(verbose_name="Курс")

    def __str__(self):
        return f"{self.name} (курс {self.course})"


# === Клуб ===
class Club(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название клуба")
    description = models.TextField(blank=True, verbose_name="Описание")

    def __str__(self):
        return self.name


# === Студент ===
class Student(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Имя")
    last_name = models.CharField(max_length=50, verbose_name="Фамилия")
    age = models.IntegerField(verbose_name="Возраст")

    # связь с Group
    group = models.ForeignKey(Group, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Группа")

    # связь с Club
    clubs = models.ManyToManyField(Club, blank=True, verbose_name="Клубы")

    photo = models.ImageField(
        upload_to='students/%Y/%m/',
        blank=True,
        null=True,
        verbose_name="Фото"
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
