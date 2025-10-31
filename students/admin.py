from django.contrib import admin
from django.utils.html import format_html
from .models import Student, Group, Club


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ('name', 'course')
    search_fields = ('name',)


@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'age', 'group', 'photo_preview')
    search_fields = ('first_name', 'last_name', 'group__name')
    readonly_fields = ('photo_preview',)
    filter_horizontal = ('clubs',)  # добавим выбор клубов прямо в админке

    def photo_preview(self, obj):
        if obj.photo:
            return format_html(
                '<img src="{}" style="width:60px; height:60px; object-fit:cover; border-radius:4px;" />',
                obj.photo.url
            )
        return '-'
    photo_preview.short_description = 'Фото'
