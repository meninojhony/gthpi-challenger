from rest_framework import serializers
from .models import Pessoa
from datetime import date


class PessoaSerializer(serializers.ModelSerializer):
    idade = serializers.ReadOnlyField()
    
    class Meta:
        model = Pessoa
        fields = [
            'id', 'nome', 'data_nasc', 'cpf', 'sexo', 
            'altura', 'peso', 'idade', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'idade']
    
    def validate_cpf(self, value):
        """Valida formato do CPF"""
        import re
        if not re.match(r'^\d{3}\.\d{3}\.\d{3}-\d{2}$', value):
            raise serializers.ValidationError(
                "CPF deve estar no formato XXX.XXX.XXX-XX"
            )
        return value
    
    def validate_data_nasc(self, value):
        """Valida se a data de nascimento não é futura"""
        if value > date.today():
            raise serializers.ValidationError(
                "Data de nascimento não pode ser futura"
            )
        return value
    
    def validate_altura(self, value):
        """Valida se a altura está em um range válido"""
        if value <= 0 or value > 3.0:
            raise serializers.ValidationError(
                "Altura deve estar entre 0.1 e 3.0 metros"
            )
        return value
    
    def validate_peso(self, value):
        """Valida se o peso está em um range válido"""
        if value <= 0 or value > 500:
            raise serializers.ValidationError(
                "Peso deve estar entre 0.1 e 500 kg"
            )
        return value


class PesoIdealSerializer(serializers.Serializer):
    peso_ideal = serializers.FloatField(read_only=True)
    pessoa_id = serializers.IntegerField(read_only=True)
    nome = serializers.CharField(read_only=True)
    sexo = serializers.CharField(read_only=True)
    altura = serializers.FloatField(read_only=True)
    peso_atual = serializers.FloatField(read_only=True)