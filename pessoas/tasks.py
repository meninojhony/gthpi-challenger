from django.core.exceptions import ObjectDoesNotExist
from django.db import IntegrityError
from django.core.paginator import Paginator
from .models import Pessoa
from .dto import PessoaDTO, PessoaResponseDTO, PesoIdealDTO
from typing import List, Optional, Dict, Any
import math


class PessoaTask:
    """
    Classe responsável pela lógica de negócio das operações com Pessoa
    """
    
    def incluir(self, pessoa_dto: PessoaDTO) -> PessoaResponseDTO:
        """Inclui uma nova pessoa no banco de dados"""
        try:
            pessoa = Pessoa()
            pessoa.nome = pessoa_dto.nome
            pessoa.data_nasc = pessoa_dto.data_nasc
            pessoa.cpf = pessoa_dto.cpf
            pessoa.sexo = pessoa_dto.sexo
            pessoa.altura = pessoa_dto.altura
            pessoa.peso = pessoa_dto.peso
            pessoa.save()
            
            return self._pessoa_to_dto(pessoa)
            
        except IntegrityError as e:
            if 'cpf' in str(e).lower():
                raise ValueError("CPF já cadastrado no sistema")
            raise ValueError(f"Erro de integridade: {str(e)}")
        except Exception as e:
            raise ValueError(f"Erro ao incluir pessoa: {str(e)}")
    
    def alterar(self, pessoa_id: int, pessoa_dto: PessoaDTO) -> PessoaResponseDTO:
        """Altera uma pessoa existente"""
        try:
            pessoa = Pessoa.objects.get(id=pessoa_id)
            
            pessoa.nome = pessoa_dto.nome
            pessoa.data_nasc = pessoa_dto.data_nasc
            pessoa.cpf = pessoa_dto.cpf
            pessoa.sexo = pessoa_dto.sexo
            pessoa.altura = pessoa_dto.altura
            pessoa.peso = pessoa_dto.peso
            
            pessoa.save()
            
            return self._pessoa_to_dto(pessoa)
            
        except ObjectDoesNotExist:
            raise ValueError(f"Pessoa com ID {pessoa_id} não encontrada")
        except IntegrityError as e:
            if 'cpf' in str(e).lower():
                raise ValueError("CPF já cadastrado no sistema")
            raise ValueError(f"Erro de integridade: {str(e)}")
        except Exception as e:
            raise ValueError(f"Erro ao alterar pessoa: {str(e)}")
    
    def excluir(self, pessoa_id: int) -> bool:
        """Exclui uma pessoa do banco de dados"""
        try:
            pessoa = Pessoa.objects.get(id=pessoa_id)
            pessoa.delete()
            return True
            
        except ObjectDoesNotExist:
            raise ValueError(f"Pessoa com ID {pessoa_id} não encontrada")
        except Exception as e:
            raise ValueError(f"Erro ao excluir pessoa: {str(e)}")
    
    def pesquisar(self, pessoa_id: int) -> PessoaResponseDTO:
        """Pesquisa uma pessoa por ID"""
        try:
            pessoa = Pessoa.objects.get(id=pessoa_id)
            return self._pessoa_to_dto(pessoa)
            
        except ObjectDoesNotExist:
            raise ValueError(f"Pessoa com ID {pessoa_id} não encontrada")
        except Exception as e:
            raise ValueError(f"Erro ao pesquisar pessoa: {str(e)}")
    
    def listar_todas(self) -> List[PessoaResponseDTO]:
        """Lista todas as pessoas cadastradas"""
        try:
            pessoas = Pessoa.objects.all()
            return [self._pessoa_to_dto(pessoa) for pessoa in pessoas]
            
        except Exception as e:
            raise ValueError(f"Erro ao listar pessoas: {str(e)}")

    def listar_paginado(self, page: int, page_size: int) -> Dict[str, Any]:
        """
        Lista pessoas com paginação
        
        Args:
            page: Número da página (começando em 1)
            page_size: Quantidade de itens por página
            
        Returns:
            Dicionário com dados paginados
        """
        try:
            # Busca todas as pessoas ordenadas por nome
            pessoas_queryset = Pessoa.objects.all().order_by('nome')
            
            # Cria o paginador
            paginator = Paginator(pessoas_queryset, page_size)
            
            # Ajusta a página se for inválida
            if page < 1:
                page = 1
            elif page > paginator.num_pages:
                page = paginator.num_pages if paginator.num_pages > 0 else 1
            
            # Obtém a página solicitada
            page_obj = paginator.get_page(page)
            
            # Converte para DTOs
            pessoas_dto = [self._pessoa_to_dto(pessoa) for pessoa in page_obj.object_list]
            
            return {
                'pessoas': pessoas_dto,
                'current_page': page_obj.number,
                'page_size': page_size,
                'total_items': paginator.count,
                'total_pages': paginator.num_pages,
                'has_previous': page_obj.has_previous(),
                'has_next': page_obj.has_next()
            }
            
        except Exception as e:
            raise ValueError(f"Erro ao listar pessoas paginado: {str(e)}")
    
    def pesquisar_por_cpf(self, cpf: str) -> Optional[PessoaResponseDTO]:
        """Pesquisa uma pessoa por CPF"""
        try:
            pessoa = Pessoa.objects.get(cpf=cpf)
            return self._pessoa_to_dto(pessoa)
            
        except ObjectDoesNotExist:
            return None
        except Exception as e:
            raise ValueError(f"Erro ao pesquisar pessoa por CPF: {str(e)}")
    
    def calcular_peso_ideal(self, pessoa_id: int) -> PesoIdealDTO:
        """Calcula o peso ideal de uma pessoa"""
        try:
            pessoa = Pessoa.objects.get(id=pessoa_id)
            peso_ideal = pessoa.calcular_peso_ideal()
            
            return PesoIdealDTO(
                peso_ideal=peso_ideal,
                pessoa_id=pessoa.id,
                nome=pessoa.nome,
                sexo=pessoa.sexo,
                altura=pessoa.altura,
                peso_atual=pessoa.peso
            )
            
        except ObjectDoesNotExist:
            raise ValueError(f"Pessoa com ID {pessoa_id} não encontrada")
        except Exception as e:
            raise ValueError(f"Erro ao calcular peso ideal: {str(e)}")
    
    def _pessoa_to_dto(self, pessoa: Pessoa) -> PessoaResponseDTO:
        """Converte modelo Pessoa para DTO de resposta"""
        return PessoaResponseDTO(
            id=pessoa.id,
            nome=pessoa.nome,
            data_nasc=pessoa.data_nasc,
            cpf=pessoa.cpf,
            sexo=pessoa.sexo,
            altura=pessoa.altura,
            peso=pessoa.peso,
            idade=pessoa.idade,
            created_at=pessoa.created_at.isoformat(),
            updated_at=pessoa.updated_at.isoformat()
        )