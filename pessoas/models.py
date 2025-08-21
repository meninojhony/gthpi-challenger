from django.db import models
from django.core.validators import RegexValidator
from datetime import date


class Pessoa(models.Model):
    SEXO_CHOICES = [
        ('M', 'Masculino'),
        ('F', 'Feminino'),
    ]
    
    cpf_validator = RegexValidator(
        regex=r'^\d{3}\.\d{3}\.\d{3}-\d{2}$',
        message='CPF deve estar no formato XXX.XXX.XXX-XX'
    )
    
    nome = models.CharField(max_length=255, verbose_name='Nome')
    data_nasc = models.DateField(verbose_name='Data de Nascimento')
    cpf = models.CharField(
        max_length=14, 
        unique=True, 
        validators=[cpf_validator],
        verbose_name='CPF'
    )
    sexo = models.CharField(
        max_length=1, 
        choices=SEXO_CHOICES,
        verbose_name='Sexo'
    )
    altura = models.FloatField(verbose_name='Altura (m)')
    peso = models.FloatField(verbose_name='Peso (kg)')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
    
    def calcular_peso_ideal(self):
        """
        Calcula o peso ideal baseado no sexo e altura da pessoa.
        Para homens: (72,7 * altura) - 58
        Para mulheres: (62,1 * altura) - 44,7
        """
        if self.sexo == 'M':
            return round((72.7 * self.altura) - 58, 2)
        elif self.sexo == 'F':
            return round((62.1 * self.altura) - 44.7, 2)
        else:
            raise ValueError("Sexo deve ser 'M' ou 'F'")
    
    @property
    def idade(self):
        """Calcula a idade baseada na data de nascimento"""
        if not self.data_nasc:
            return 0
        
        today = date.today()
        return today.year - self.data_nasc.year - ((today.month, today.day) < (self.data_nasc.month, self.data_nasc.day))
    
    def __str__(self):
        return f"{self.nome} - {self.cpf}"
    
    class Meta:
        verbose_name = 'Pessoa'
        verbose_name_plural = 'Pessoas'
        ordering = ['nome']
