from django.contrib import admin

from api.models import User,Profile,Todo

# Register your models here.


class Useradmin(admin.ModelAdmin):
    list_display =["username","email"]



class Profileadmin(admin.ModelAdmin):
    list_editeable =["verified"]
    list_display = ['user', 'full_name' ,'verified']



class TodoAdmin(admin.ModelAdmin):
    list_editable = ['completed']
    list_display = ['user', 'title' ,'completed', 'date']



admin.site.register(User,Useradmin)
admin.site.register(Profile,Profileadmin)
admin.site.register(Todo,TodoAdmin)