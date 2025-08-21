from django.contrib import admin
from .models import Pessoa


@admin.register(Pessoa)
class PessoaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'cpf', 'sexo', 'data_nasc', 'altura', 'peso', 'idade']
    list_filter = ['sexo', 'data_nasc']
    search_fields = ['nome', 'cpf']
    readonly_fields = ['created_at', 'updated_at', 'idade']
    ordering = ['nome']
    
    fieldsets = (
        ('Informações Pessoais', {
            'fields': ('nome', 'data_nasc', 'cpf', 'sexo')
        }),
        ('Informações Físicas', {
            'fields': ('altura', 'peso')
        }),
        ('Informações do Sistema', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
