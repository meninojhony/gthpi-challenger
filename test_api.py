#!/usr/bin/env python
"""
Script de teste para validar a API de Pessoas
"""

import os
import sys
import django
from datetime import date

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pessoa_manager.settings')
django.setup()

from pessoas.models import Pessoa
from pessoas.dto import PessoaDTO
from pessoas.services import PessoaService


def test_pessoa_model():
    """Testa o modelo Pessoa"""
    print("=== Testando Modelo Pessoa ===")
    
    # Criar uma pessoa usando o construtor personalizado
    pessoa = Pessoa(
        nome="João Silva",
        data_nasc=date(1990, 5, 15),
        cpf="123.456.789-01",
        sexo="M",
        altura=1.75,
        peso=70.5
    )
    
    print(f"Pessoa criada: {pessoa}")
    print(f"Idade: {pessoa.idade}")
    print(f"Peso ideal: {pessoa.calcular_peso_ideal()}")
    
    # Salvar no banco
    pessoa.save()
    print(f"Pessoa salva com ID: {pessoa.id}")
    
    return pessoa


def test_pessoa_service():
    """Testa o serviço de Pessoa"""
    print("\n=== Testando Serviço Pessoa ===")
    
    service = PessoaService()
    
    # Dados para teste
    dados_pessoa = {
        'nome': 'Maria Oliveira',
        'data_nasc': '1985-03-20',
        'cpf': '987.654.321-00',
        'sexo': 'F',
        'altura': 1.65,
        'peso': 60.0
    }
    
    # Incluir pessoa
    print("Incluindo pessoa...")
    resultado = service.incluir_pessoa(dados_pessoa)
    print(f"Resultado: {resultado}")
    
    pessoa_id = resultado['id']
    
    # Pesquisar pessoa
    print(f"\nPesquisando pessoa ID {pessoa_id}...")
    pessoa_encontrada = service.pesquisar_pessoa(pessoa_id)
    print(f"Pessoa encontrada: {pessoa_encontrada}")
    
    # Calcular peso ideal
    print(f"\nCalculando peso ideal para pessoa ID {pessoa_id}...")
    peso_ideal = service.calcular_peso_ideal(pessoa_id)
    print(f"Peso ideal: {peso_ideal}")
    
    # Listar todas as pessoas
    print("\nListando todas as pessoas...")
    todas_pessoas = service.listar_pessoas()
    print(f"Total de pessoas: {len(todas_pessoas)}")
    for pessoa in todas_pessoas:
        print(f"- {pessoa['nome']} ({pessoa['cpf']})")
    
    return pessoa_id


def test_peso_ideal():
    """Testa cálculo de peso ideal"""
    print("\n=== Testando Cálculo de Peso Ideal ===")
    
    # Homem
    pessoa_m = Pessoa(
        nome="Teste Homem",
        data_nasc=date(1990, 1, 1),
        cpf="111.111.111-11",
        sexo="M",
        altura=1.80,
        peso=80.0
    )
    peso_ideal_m = pessoa_m.calcular_peso_ideal()
    print(f"Homem 1.80m - Peso ideal: {peso_ideal_m}kg")
    
    # Mulher
    pessoa_f = Pessoa(
        nome="Teste Mulher",
        data_nasc=date(1990, 1, 1),
        cpf="222.222.222-22",
        sexo="F",
        altura=1.65,
        peso=60.0
    )
    peso_ideal_f = pessoa_f.calcular_peso_ideal()
    print(f"Mulher 1.65m - Peso ideal: {peso_ideal_f}kg")


def main():
    """Função principal de teste"""
    print("Iniciando testes da API de Pessoas...\n")
    
    try:
        # Limpar dados existentes
        Pessoa.objects.all().delete()
        
        # Executar testes
        test_pessoa_model()
        test_pessoa_service()
        test_peso_ideal()
        
        print("\n=== Todos os testes executados com sucesso! ===")
        
    except Exception as e:
        print(f"\nErro durante os testes: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()