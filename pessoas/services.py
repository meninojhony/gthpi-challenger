from .tasks import PessoaTask
from .dto import PessoaDTO, PessoaResponseDTO, PesoIdealDTO
from .serializers import PessoaSerializer
from typing import List, Optional, Dict, Any
import json


class PessoaService:
    """
    Classe de serviço que atua como intermediária entre o controller e as tasks
    Responsável por processar DTOs e coordenar operações
    """
    
    def __init__(self):
        self.pessoa_task = PessoaTask()
    
    def incluir_pessoa(self, dados: Dict[str, Any]) -> Dict[str, Any]:
        """
        Inclui uma nova pessoa
        
        Args:
            dados: Dicionário com os dados da pessoa do frontend
            
        Returns:
            Dicionário com os dados da pessoa criada
        """
        try:
            pessoa_dto = self._dict_to_pessoa_dto(dados)
            resultado = self.pessoa_task.incluir(pessoa_dto)
            return self._pessoa_response_dto_to_dict(resultado)
            
        except Exception as e:
            raise ValueError(f"Erro no serviço de inclusão: {str(e)}")
    
    def alterar_pessoa(self, pessoa_id: int, dados: Dict[str, Any]) -> Dict[str, Any]:
        """
        Altera uma pessoa existente
        
        Args:
            pessoa_id: ID da pessoa a ser alterada
            dados: Dicionário com os novos dados da pessoa
            
        Returns:
            Dicionário com os dados da pessoa alterada
        """
        try:
            pessoa_dto = self._dict_to_pessoa_dto(dados)
            resultado = self.pessoa_task.alterar(pessoa_id, pessoa_dto)
            return self._pessoa_response_dto_to_dict(resultado)
            
        except Exception as e:
            raise ValueError(f"Erro no serviço de alteração: {str(e)}")
    
    def excluir_pessoa(self, pessoa_id: int) -> Dict[str, Any]:
        """
        Exclui uma pessoa
        
        Args:
            pessoa_id: ID da pessoa a ser excluída
            
        Returns:
            Dicionário com status da operação
        """
        try:
            resultado = self.pessoa_task.excluir(pessoa_id)
            return {
                'success': resultado,
                'message': 'Pessoa excluída com sucesso' if resultado else 'Falha ao excluir pessoa'
            }
            
        except Exception as e:
            raise ValueError(f"Erro no serviço de exclusão: {str(e)}")
    
    def pesquisar_pessoa(self, pessoa_id: int) -> Dict[str, Any]:
        """
        Pesquisa uma pessoa por ID
        
        Args:
            pessoa_id: ID da pessoa a ser pesquisada
            
        Returns:
            Dicionário com os dados da pessoa encontrada
        """
        try:
            resultado = self.pessoa_task.pesquisar(pessoa_id)
            return self._pessoa_response_dto_to_dict(resultado)
            
        except Exception as e:
            raise ValueError(f"Erro no serviço de pesquisa: {str(e)}")
    
    def listar_pessoas(self) -> List[Dict[str, Any]]:
        """
        Lista todas as pessoas cadastradas
        
        Returns:
            Lista de dicionários com os dados das pessoas
        """
        try:
            resultado = self.pessoa_task.listar_todas()
            return [self._pessoa_response_dto_to_dict(pessoa) for pessoa in resultado]
            
        except Exception as e:
            raise ValueError(f"Erro no serviço de listagem: {str(e)}")

    def listar_pessoas_paginado(self, page: int, page_size: int) -> Dict[str, Any]:
        """
        Lista pessoas com paginação
        
        Args:
            page: Número da página (começando em 1)
            page_size: Quantidade de itens por página
            
        Returns:
            Dicionário com dados paginados
        """
        try:
            resultado = self.pessoa_task.listar_paginado(page, page_size)
            
            return {
                'pessoas': [self._pessoa_response_dto_to_dict(pessoa) for pessoa in resultado['pessoas']],
                'current_page': resultado['current_page'],
                'page_size': resultado['page_size'],
                'total_items': resultado['total_items'],
                'total_pages': resultado['total_pages'],
                'has_previous': resultado['has_previous'],
                'has_next': resultado['has_next']
            }
            
        except Exception as e:
            raise ValueError(f"Erro no serviço de listagem paginada: {str(e)}")
    
    def pesquisar_por_cpf(self, cpf: str) -> Optional[Dict[str, Any]]:
        """
        Pesquisa uma pessoa por CPF
        
        Args:
            cpf: CPF da pessoa a ser pesquisada
            
        Returns:
            Dicionário com os dados da pessoa encontrada ou None
        """
        try:
            resultado = self.pessoa_task.pesquisar_por_cpf(cpf)
            return self._pessoa_response_dto_to_dict(resultado) if resultado else None
            
        except Exception as e:
            raise ValueError(f"Erro no serviço de pesquisa por CPF: {str(e)}")
    
    def calcular_peso_ideal(self, pessoa_id: int) -> Dict[str, Any]:
        """
        Calcula o peso ideal de uma pessoa
        
        Args:
            pessoa_id: ID da pessoa
            
        Returns:
            Dicionário com os dados do peso ideal
        """
        try:
            resultado = self.pessoa_task.calcular_peso_ideal(pessoa_id)
            return {
                'peso_ideal': resultado.peso_ideal,
                'pessoa_id': resultado.pessoa_id,
                'nome': resultado.nome,
                'sexo': resultado.sexo,
                'altura': resultado.altura,
                'peso_atual': resultado.peso_atual,
                'diferenca': round(resultado.peso_ideal - resultado.peso_atual, 2)
            }
            
        except Exception as e:
            raise ValueError(f"Erro no serviço de cálculo de peso ideal: {str(e)}")
    
    def _dict_to_pessoa_dto(self, dados: Dict[str, Any]) -> PessoaDTO:
        """Converte dicionário em PessoaDTO"""
        from datetime import datetime
        
        # Converte string de data para objeto date se necessário
        data_nasc = dados['data_nasc']
        if isinstance(data_nasc, str):
            data_nasc = datetime.strptime(data_nasc, '%Y-%m-%d').date()
        
        return PessoaDTO(
            nome=dados['nome'],
            data_nasc=data_nasc,
            cpf=dados['cpf'],
            sexo=dados['sexo'],
            altura=float(dados['altura']),
            peso=float(dados['peso']),
            id=dados.get('id')
        )
    
    def _pessoa_response_dto_to_dict(self, dto: PessoaResponseDTO) -> Dict[str, Any]:
        """Converte PessoaResponseDTO em dicionário"""
        return {
            'id': dto.id,
            'nome': dto.nome,
            'data_nasc': dto.data_nasc.isoformat(),
            'cpf': dto.cpf,
            'sexo': dto.sexo,
            'altura': dto.altura,
            'peso': dto.peso,
            'idade': dto.idade,
            'created_at': dto.created_at,
            'updated_at': dto.updated_at
        }