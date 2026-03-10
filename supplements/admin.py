from django.contrib import admin

from supplements.models import Category, Company, Supplement

# Register your models here.
admin.site.register(Category)
admin.site.register(Company)


@admin.register(Supplement)
class SupplementAdmin(admin.ModelAdmin):
    exclude = ('user',)
    list_display = ('name', 'company', 'category', 'price', 'quantity', 'user')

    def save_model(self, request, obj, form, change):
        if not obj.pk:
            obj.user = request.user
        super().save_model(request, obj, form, change)
