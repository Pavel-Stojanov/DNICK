from django.contrib import admin

from books.models import Genre, Author, Book

# Register your models here.
admin.site.register(Genre)
admin.site.register(Author)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    exclude = ('user',)
    list_display = ('title','author','genre','rental_price','available_copies','user')

    def save_model(self, request, obj, form, change):
        if not obj.pk:
            obj.user = request.user
        super().save_model(request,obj,form,change)