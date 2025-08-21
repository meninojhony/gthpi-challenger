from django.core.management.base import BaseCommand
from django.db import transaction
from pessoas.models import Pessoa
from datetime import date, datetime
from random import uniform


class Command(BaseCommand):
    help = 'Popula o banco de dados com dados de exemplo de pessoas'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Remove todas as pessoas existentes antes de criar novas',
        )

    def handle(self, *args, **options):
        self.stdout.write("Iniciando seed de pessoas...")

        # Limpar dados existentes se solicitado
        if options['clear']:
            self.stdout.write("Removendo pessoas existentes...")
            Pessoa.objects.all().delete()
            self.stdout.write(self.style.SUCCESS("Pessoas removidas com sucesso!"))

        # Dados de exemplo com variabilidade
        pessoas_seed = [
            # Pessoas com peso ideal
            {
                'nome': 'Ana Carolina Silva',
                'data_nasc': date(1995, 3, 15),
                'cpf': '123.456.789-01',
                'sexo': 'F',
                'altura': 1.65,
                'peso': 57.8,  # Próximo ao ideal para mulher 1.65m (57.77kg)
            },
            {
                'nome': 'Carlos Eduardo Santos',
                'data_nasc': date(1988, 7, 22),
                'cpf': '234.567.890-12',
                'sexo': 'M',
                'altura': 1.75,
                'peso': 69.2,  # Próximo ao ideal para homem 1.75m (69.23kg)
            },
            
            # Pessoas acima do peso
            {
                'nome': 'Mariana Ferreira Lima',
                'data_nasc': date(1992, 11, 8),
                'cpf': '345.678.901-23',
                'sexo': 'F',
                'altura': 1.60,
                'peso': 70.0,  # Acima do ideal (54.66kg)
            },
            {
                'nome': 'Roberto Oliveira Costa',
                'data_nasc': date(1985, 1, 30),
                'cpf': '456.789.012-34',
                'sexo': 'M',
                'altura': 1.80,
                'peso': 85.0,  # Acima do ideal (72.86kg)
            },
            
            # Pessoas abaixo do peso
            {
                'nome': 'Julia Mendes Ribeiro',
                'data_nasc': date(1998, 6, 12),
                'cpf': '567.890.123-45',
                'sexo': 'F',
                'altura': 1.70,
                'peso': 50.0,  # Abaixo do ideal (60.87kg)
            },
            {
                'nome': 'Fernando Pereira Alves',
                'data_nasc': date(1993, 9, 5),
                'cpf': '678.901.234-56',
                'sexo': 'M',
                'altura': 1.78,
                'peso': 65.0,  # Abaixo do ideal (71.41kg)
            },
            
            # Pessoas mais velhas
            {
                'nome': 'Maria José da Silva',
                'data_nasc': date(1965, 4, 18),
                'cpf': '789.012.345-67',
                'sexo': 'F',
                'altura': 1.58,
                'peso': 62.0,
            },
            {
                'nome': 'José Carlos Barbosa',
                'data_nasc': date(1960, 12, 3),
                'cpf': '890.123.456-78',
                'sexo': 'M',
                'altura': 1.72,
                'peso': 75.0,
            },
            
            # Pessoas mais jovens
            {
                'nome': 'Isabella Santos Rodrigues',
                'data_nasc': date(2001, 8, 25),
                'cpf': '901.234.567-89',
                'sexo': 'F',
                'altura': 1.68,
                'peso': 55.0,
            },
            {
                'nome': 'Gabriel Lima Souza',
                'data_nasc': date(2000, 2, 14),
                'cpf': '012.345.678-90',
                'sexo': 'M',
                'altura': 1.85,
                'peso': 78.0,
            },
            
            # Pessoas com características específicas
            {
                'nome': 'Beatriz Oliveira Martins',
                'data_nasc': date(1990, 10, 7),
                'cpf': '111.222.333-44',
                'sexo': 'F',
                'altura': 1.72,  # Mulher alta
                'peso': 58.0,
            },
            {
                'nome': 'Pedro Henrique Almeida',
                'data_nasc': date(1987, 5, 19),
                'cpf': '222.333.444-55',
                'sexo': 'M',
                'altura': 1.68,  # Homem mais baixo
                'peso': 68.0,
            },
            
            # Casos extremos para teste
            {
                'nome': 'Larissa Cristina Neves',
                'data_nasc': date(1994, 3, 2),
                'cpf': '333.444.555-66',
                'sexo': 'F',
                'altura': 1.55,  # Mais baixa
                'peso': 45.0,   # Peso baixo
            },
            {
                'nome': 'Marcos Antonio Silva',
                'data_nasc': date(1982, 11, 27),
                'cpf': '444.555.666-77',
                'sexo': 'M',
                'altura': 1.90,  # Mais alto
                'peso': 95.0,   # Peso alto
            },
            
            # Pessoas com nomes compostos
            {
                'nome': 'Ana Paula dos Santos Ferreira',
                'data_nasc': date(1991, 7, 11),
                'cpf': '555.666.777-88',
                'sexo': 'F',
                'altura': 1.63,
                'peso': 59.0,
            },
        ]

        # Criar pessoas no banco de dados
        created_count = 0
        
        with transaction.atomic():
            for pessoa_data in pessoas_seed:
                # Verificar se CPF já existe
                if not Pessoa.objects.filter(cpf=pessoa_data['cpf']).exists():
                    pessoa = Pessoa()
                    pessoa.nome = pessoa_data['nome']
                    pessoa.data_nasc = pessoa_data['data_nasc']
                    pessoa.cpf = pessoa_data['cpf']
                    pessoa.sexo = pessoa_data['sexo']
                    pessoa.altura = pessoa_data['altura']
                    pessoa.peso = pessoa_data['peso']
                    
                    try:
                        pessoa.save()
                        created_count += 1
                        
                        # Calcular e mostrar peso ideal
                        peso_ideal = pessoa.calcular_peso_ideal()
                        diferenca = peso_ideal - pessoa.peso
                        status = "ideal" if abs(diferenca) < 2 else ("acima" if diferenca < 0 else "abaixo")
                        
                        self.stdout.write(
                            f"[OK] {pessoa.nome} - {pessoa.sexo} - "
                            f"Peso: {pessoa.peso}kg, Ideal: {peso_ideal}kg ({status})"
                        )
                        
                    except Exception as e:
                        self.stdout.write(
                            self.style.ERROR(f"Erro ao criar {pessoa_data['nome']}: {e}")
                        )
                else:
                    self.stdout.write(
                        self.style.WARNING(f"CPF {pessoa_data['cpf']} já existe, pulando...")
                    )

        # Estatísticas finais
        total_pessoas = Pessoa.objects.count()
        
        self.stdout.write("\n" + "="*60)
        self.stdout.write(self.style.SUCCESS(f"Seed concluído com sucesso!"))
        self.stdout.write(f"Pessoas criadas nesta execução: {created_count}")
        self.stdout.write(f"Total de pessoas no banco: {total_pessoas}")
        
        # Estatísticas por sexo
        homens = Pessoa.objects.filter(sexo='M').count()
        mulheres = Pessoa.objects.filter(sexo='F').count()
        self.stdout.write(f"Homens: {homens} | Mulheres: {mulheres}")
        
        # Estatísticas de idade
        hoje = date.today()
        idades = []
        for pessoa in Pessoa.objects.all():
            idade = hoje.year - pessoa.data_nasc.year
            if (hoje.month, hoje.day) < (pessoa.data_nasc.month, pessoa.data_nasc.day):
                idade -= 1
            idades.append(idade)
        
        if idades:
            idade_min = min(idades)
            idade_max = max(idades)
            idade_media = sum(idades) / len(idades)
            self.stdout.write(f"Idades: {idade_min}-{idade_max} anos (média: {idade_media:.1f})")
        
        self.stdout.write("="*60)
        self.stdout.write("\nComandos úteis:")
        self.stdout.write("- Listar pessoas: python manage.py shell -c \"from pessoas.models import Pessoa; [print(f'{p.nome} - {p.cpf}') for p in Pessoa.objects.all()]\"")
        self.stdout.write("- Limpar e recriar: python manage.py seed_pessoas --clear")
        self.stdout.write("- Adicionar mais: python manage.py seed_pessoas")