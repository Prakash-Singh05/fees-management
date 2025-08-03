from django.contrib import admin

from userAccounts.models import Account

# Register your models here.

class AccountAdmin(admin.ModelAdmin):
    list_display=('username','first_name','last_name','email','phone_number','is_superuser')
admin.site.register(Account,AccountAdmin)


# Replace 'admin' with the username of the user you want to promote
