from django.urls import path
from . import views

app_name = 'pessoas'

urlpatterns = [
    # Endpoints principais (CRUD)
    path('', views.listar_pessoas, name='listar-pessoas'),
    path('incluir/', views.incluir_pessoa, name='incluir-pessoa'),
    path('<int:pessoa_id>/', views.pesquisar_pessoa, name='pesquisar-pessoa'),
    path('<int:pessoa_id>/alterar/', views.alterar_pessoa, name='alterar-pessoa'),
    path('<int:pessoa_id>/excluir/', views.excluir_pessoa, name='excluir-pessoa'),
    
    # Endpoints adicionais
    path('cpf/<str:cpf>/', views.pesquisar_por_cpf, name='pesquisar-por-cpf'),
    path('<int:pessoa_id>/peso-ideal/', views.calcular_peso_ideal, name='calcular-peso-ideal'),
]