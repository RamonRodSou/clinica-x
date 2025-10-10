from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, PDFReport 
@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Campos Personalizados', {'fields': ('nome', 'crm', 'clinica')}),
    )
    list_display = ('email', 'username', 'nome', 'is_staff')

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    # Campos que aparecem no admin
    list_display = ('username', 'email', 'nome', 'clinica', 'crm', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active')
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Informações Pessoais', {'fields': ('email', 'nome', 'crm', 'clinica')}),
        ('Permissões', {'fields': ('is_staff', 'is_active', 'groups', 'user_permissions')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'is_staff', 'is_active')}
        ),
    )
    search_fields = ('username', 'email')
    ordering = ('username',)