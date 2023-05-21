from django.contrib import admin
from .models import *


# Register your models here.
class UserAdmin(admin.ModelAdmin):
    list_display = [field.name for field in User._meta.fields]
    filter_horizontal = ()
    list_filter = [field.name for field in User._meta.fields]
    fieldsets = ()

    def get_list_filter(self, request):
        excluded_fields = ['password', 'user_id']
        filter_fields = [field.name for field in User._meta.fields if field.name not in excluded_fields]
        return filter_fields


admin.site.register(User, UserAdmin)
