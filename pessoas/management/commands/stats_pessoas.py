from django.core.management.base import BaseCommand
from pessoas.models import Pessoa
from datetime import date


class Command(BaseCommand):
    help = 'Mostra estatísticas das pessoas cadastradas'

    def handle(self, *args, **options):
        self.stdout.write("=== ESTATÍSTICAS DO BANCO DE DADOS ===\n")

        total = Pessoa.objects.count()
        if total == 0:
            self.stdout.write("Nenhuma pessoa cadastrada.")
            self.stdout.write("Execute: python manage.py seed_pessoas --clear")
            return

        self.stdout.write(f"Total de pessoas: {total}")

        # Estatísticas por sexo
        homens = Pessoa.objects.filter(sexo='M').count()
        mulheres = Pessoa.objects.filter(sexo='F').count()
        self.stdout.write(f"Homens: {homens} ({homens/total*100:.1f}%)")
        self.stdout.write(f"Mulheres: {mulheres} ({mulheres/total*100:.1f}%)")

        # Estatísticas de idade
        hoje = date.today()
        idades = []
        for pessoa in Pessoa.objects.all():
            idades.append(pessoa.idade)

        if idades:
            idade_min = min(idades)
            idade_max = max(idades)
            idade_media = sum(idades) / len(idades)
            self.stdout.write(f"\nIdades: {idade_min} - {idade_max} anos")
            self.stdout.write(f"Idade média: {idade_media:.1f} anos")

        # Estatísticas de peso ideal
        self.stdout.write("\n=== ANÁLISE DE PESO IDEAL ===")
        
        no_peso_ideal = 0
        acima_peso = 0
        abaixo_peso = 0
        
        for pessoa in Pessoa.objects.all():
            peso_ideal = pessoa.calcular_peso_ideal()
            diferenca = peso_ideal - pessoa.peso
            
            if abs(diferenca) < 2:  # Margem de 2kg para "ideal"
                no_peso_ideal += 1
            elif diferenca < 0:  # Peso atual > ideal
                acima_peso += 1
            else:  # Peso atual < ideal
                abaixo_peso += 1

        self.stdout.write(f"No peso ideal (±2kg): {no_peso_ideal} ({no_peso_ideal/total*100:.1f}%)")
        self.stdout.write(f"Acima do peso: {acima_peso} ({acima_peso/total*100:.1f}%)")
        self.stdout.write(f"Abaixo do peso: {abaixo_peso} ({abaixo_peso/total*100:.1f}%)")

        # Top 5 pessoas com maior diferença do peso ideal
        self.stdout.write("\n=== CASOS MAIS EXTREMOS ===")
        
        pessoas_com_diferenca = []
        for pessoa in Pessoa.objects.all():
            peso_ideal = pessoa.calcular_peso_ideal()
            diferenca = abs(peso_ideal - pessoa.peso)
            pessoas_com_diferenca.append((pessoa, diferenca, peso_ideal))
        
        # Ordenar por maior diferença
        pessoas_com_diferenca.sort(key=lambda x: x[1], reverse=True)
        
        self.stdout.write("Maiores diferenças do peso ideal:")
        for i, (pessoa, diferenca, peso_ideal) in enumerate(pessoas_com_diferenca[:5], 1):
            status = "acima" if pessoa.peso > peso_ideal else "abaixo"
            self.stdout.write(
                f"{i}. {pessoa.nome} - {diferenca:.1f}kg {status} do ideal "
                f"({pessoa.peso}kg vs {peso_ideal:.1f}kg)"
            )

        # Estatísticas por faixa etária
        self.stdout.write("\n=== DISTRIBUIÇÃO POR FAIXA ETÁRIA ===")
        jovens = sum(1 for idade in idades if idade < 30)
        adultos = sum(1 for idade in idades if 30 <= idade < 50)
        maduros = sum(1 for idade in idades if idade >= 50)
        
        self.stdout.write(f"Jovens (<30 anos): {jovens} ({jovens/total*100:.1f}%)")
        self.stdout.write(f"Adultos (30-49 anos): {adultos} ({adultos/total*100:.1f}%)")
        self.stdout.write(f"Maduros (50+ anos): {maduros} ({maduros/total*100:.1f}%)")

        self.stdout.write("\n" + "="*50)
        self.stdout.write("Comandos úteis:")
        self.stdout.write("- python manage.py seed_pessoas --clear  # Recriar dados")
        self.stdout.write("- python manage.py seed_pessoas          # Adicionar mais")
        self.stdout.write("- python manage.py stats_pessoas         # Ver estatísticas")