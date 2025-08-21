from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.http import JsonResponse
from .services import PessoaService
from .serializers import PessoaSerializer, PesoIdealSerializer
import json


class PessoaController:
    """
    Controller responsável por gerenciar as requisições REST para Pessoa
    """
    
    def __init__(self):
        self.pessoa_service = PessoaService()


@api_view(['POST'])
def incluir_pessoa(request):
    """
    Endpoint para incluir uma nova pessoa
    POST /api/pessoas/
    """
    controller = PessoaController()
    
    try:
        dados = request.data
        resultado = controller.pessoa_service.incluir_pessoa(dados)
        
        return Response(
            {
                'success': True,
                'data': resultado,
                'message': 'Pessoa incluída com sucesso'
            },
            status=status.HTTP_201_CREATED
        )
        
    except ValueError as e:
        return Response(
            {
                'success': False,
                'error': str(e),
                'message': 'Erro ao incluir pessoa'
            },
            status=status.HTTP_400_BAD_REQUEST
        )
    except Exception as e:
        return Response(
            {
                'success': False,
                'error': 'Erro interno do servidor',
                'message': str(e)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['PUT'])
def alterar_pessoa(request, pessoa_id):
    """
    Endpoint para alterar uma pessoa existente
    PUT /api/pessoas/{id}/
    """
    controller = PessoaController()
    
    try:
        dados = request.data
        resultado = controller.pessoa_service.alterar_pessoa(pessoa_id, dados)
        
        return Response(
            {
                'success': True,
                'data': resultado,
                'message': 'Pessoa alterada com sucesso'
            },
            status=status.HTTP_200_OK
        )
        
    except ValueError as e:
        return Response(
            {
                'success': False,
                'error': str(e),
                'message': 'Erro ao alterar pessoa'
            },
            status=status.HTTP_400_BAD_REQUEST
        )
    except Exception as e:
        return Response(
            {
                'success': False,
                'error': 'Erro interno do servidor',
                'message': str(e)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['DELETE'])
def excluir_pessoa(request, pessoa_id):
    """
    Endpoint para excluir uma pessoa
    DELETE /api/pessoas/{id}/
    """
    controller = PessoaController()
    
    try:
        resultado = controller.pessoa_service.excluir_pessoa(pessoa_id)
        
        return Response(
            {
                'success': True,
                'data': resultado,
                'message': 'Pessoa excluída com sucesso'
            },
            status=status.HTTP_200_OK
        )
        
    except ValueError as e:
        return Response(
            {
                'success': False,
                'error': str(e),
                'message': 'Erro ao excluir pessoa'
            },
            status=status.HTTP_400_BAD_REQUEST
        )
    except Exception as e:
        return Response(
            {
                'success': False,
                'error': 'Erro interno do servidor',
                'message': str(e)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
def pesquisar_pessoa(request, pessoa_id):
    """
    Endpoint para pesquisar uma pessoa por ID
    GET /api/pessoas/{id}/
    """
    controller = PessoaController()
    
    try:
        resultado = controller.pessoa_service.pesquisar_pessoa(pessoa_id)
        
        return Response(
            {
                'success': True,
                'data': resultado,
                'message': 'Pessoa encontrada'
            },
            status=status.HTTP_200_OK
        )
        
    except ValueError as e:
        return Response(
            {
                'success': False,
                'error': str(e),
                'message': 'Pessoa não encontrada'
            },
            status=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        return Response(
            {
                'success': False,
                'error': 'Erro interno do servidor',
                'message': str(e)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
def listar_pessoas(request):
    """
    Endpoint para listar pessoas com paginação
    GET /api/pessoas/?page=1&page_size=5
    """
    controller = PessoaController()
    
    try:
        # Parâmetros de paginação
        page = int(request.GET.get('page', 1))
        page_size = int(request.GET.get('page_size', 5))
        
        # Validar parâmetros
        if page < 1:
            page = 1
        if page_size < 1 or page_size > 100:
            page_size = 5
            
        resultado = controller.pessoa_service.listar_pessoas_paginado(page, page_size)
        
        return Response(
            {
                'success': True,
                'data': resultado['pessoas'],
                'pagination': {
                    'current_page': resultado['current_page'],
                    'page_size': resultado['page_size'],
                    'total_items': resultado['total_items'],
                    'total_pages': resultado['total_pages'],
                    'has_previous': resultado['has_previous'],
                    'has_next': resultado['has_next']
                },
                'message': f'{len(resultado["pessoas"])} pessoas encontradas (página {page} de {resultado["total_pages"]})'
            },
            status=status.HTTP_200_OK
        )
        
    except Exception as e:
        return Response(
            {
                'success': False,
                'error': 'Erro interno do servidor',
                'message': str(e)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
def pesquisar_por_cpf(request, cpf):
    """
    Endpoint para pesquisar uma pessoa por CPF
    GET /api/pessoas/cpf/{cpf}/
    """
    controller = PessoaController()
    
    try:
        resultado = controller.pessoa_service.pesquisar_por_cpf(cpf)
        
        if resultado:
            return Response(
                {
                    'success': True,
                    'data': resultado,
                    'message': 'Pessoa encontrada'
                },
                status=status.HTTP_200_OK
            )
        else:
            return Response(
                {
                    'success': False,
                    'data': None,
                    'message': 'Pessoa não encontrada'
                },
                status=status.HTTP_404_NOT_FOUND
            )
        
    except Exception as e:
        return Response(
            {
                'success': False,
                'error': 'Erro interno do servidor',
                'message': str(e)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['POST'])
def calcular_peso_ideal(request, pessoa_id):
    """
    Endpoint para calcular o peso ideal de uma pessoa
    POST /api/pessoas/{id}/peso-ideal/
    """
    controller = PessoaController()
    
    try:
        resultado = controller.pessoa_service.calcular_peso_ideal(pessoa_id)
        
        return Response(
            {
                'success': True,
                'data': resultado,
                'message': 'Peso ideal calculado com sucesso'
            },
            status=status.HTTP_200_OK
        )
        
    except ValueError as e:
        return Response(
            {
                'success': False,
                'error': str(e),
                'message': 'Erro ao calcular peso ideal'
            },
            status=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        return Response(
            {
                'success': False,
                'error': 'Erro interno do servidor',
                'message': str(e)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
