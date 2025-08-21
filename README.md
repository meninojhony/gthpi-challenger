# Sistema de Gerenciamento de Pessoas

Sistema full-stack completo para gerenciamento de pessoas desenvolvido como desafio técnico, utilizando Django REST API + Angular frontend com PostgreSQL.

## 🚀 Como Executar

### Pré-requisitos
- Python 3.8+
- Node.js 16+
- PostgreSQL
- Angular CLI

### 1. Instalar PostgreSQL
```bash
# Windows
winget install PostgreSQL.PostgreSQL

# Ou baixar: https://www.postgresql.org/download/windows/
# Configurar senha postgres: admin
```

### 2. Configurar Backend Django
```bash
# Instalar dependências
pip install -r requirements.txt

# Configurar banco
psql -U postgres -c "CREATE DATABASE pessoa_manager;"

# Migrar e popular banco
python manage.py makemigrations
python manage.py migrate
python manage.py seed_pessoas --clear

# Iniciar servidor
python manage.py runserver 8000
```

### 3. Configurar Frontend Angular
```bash
# Instalar dependências
cd frontend-angular
npm install

# Iniciar servidor
ng serve --port 4201
```

### 4. Acessar Sistema
- **Frontend**: http://localhost:4201
- **Backend API**: http://localhost:8000/api/pessoas/

---

## 🏗️ Arquitetura

### Backend (Django)
```
Controller (views.py) → Service (services.py) → Task (tasks.py) → Model (models.py) → PostgreSQL
```

### Frontend (Angular)
```
Component (pessoas.ts) → Service (pessoa.service.ts) → HTTP → Django API
```

---

## 📊 Funcionalidades

### CRUD Completo
- ✅ **Pesquisar** pessoas (ID ou CPF)
- ✅ **Listar** com paginação (5, 10, 15, 20 itens)
- ✅ **Cadastrar** com validação em tempo real
- ✅ **Editar/Excluir** diretamente da tabela
- ✅ **Calcular peso ideal** (fórmulas por sexo)

### Inovações Implementadas
- ✅ **Formatação automática**: CPF, altura (175→1.75m), peso (705→70.5kg)
- ✅ **Paginação avançada**: Navegação intuitiva
- ✅ **Validações inteligentes**: Frontend + Backend
- ✅ **Interface responsiva**: Mobile-friendly

---

## 🗄️ Banco de Dados (PostgreSQL)

### Configuração
```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "pessoa_manager",
        "USER": "postgres", 
        "PASSWORD": "admin",
        "HOST": "localhost",
        "PORT": "5432",
    }
}
```

### Modelo Pessoa
| Campo | Tipo | Validação |
|-------|------|-----------|
| nome | String(255) | Obrigatório |
| data_nasc | Date | Não futura |
| cpf | String(14) | XXX.XXX.XXX-XX, único |
| sexo | Char(1) | M ou F |
| altura | Float | 0.1-3.0 metros |
| peso | Float | 0.1-500 kg |

### Dados de Exemplo
```bash
python manage.py seed_pessoas --clear
# Cria 15 pessoas com dados realistas
# Estatísticas: 20% peso ideal, 46.7% acima, 33.3% abaixo
```

---

## 🌐 API REST

### Base URL: `http://localhost:8000/api/pessoas/`

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/?page=1&page_size=5` | Lista paginada |
| POST | `/incluir/` | Cadastrar pessoa |
| GET | `/{id}/` | Buscar por ID |
| PUT | `/{id}/alterar/` | Atualizar pessoa |
| DELETE | `/{id}/excluir/` | Excluir pessoa |
| GET | `/cpf/{cpf}/` | Buscar por CPF |
| POST | `/{id}/peso-ideal/` | Calcular peso ideal |

### Exemplo Request/Response
```json
// POST /incluir/
{
  "nome": "João Silva",
  "data_nasc": "1990-05-15", 
  "cpf": "123.456.789-01",
  "sexo": "M",
  "altura": 1.75,
  "peso": 70.5
}

// Response
{
  "success": true,
  "data": {
    "id": 1,
    "nome": "João Silva",
    "idade": 34,
    // ... outros campos
  },
  "message": "Pessoa incluída com sucesso"
}
```

---

## 🎯 Frontend Angular

### Componentes Principais
- **pessoas.ts**: Lógica do componente
- **pessoas.html**: Template com formulário e tabela
- **pessoas.css**: Estilos responsivos
- **pessoa.service.ts**: Comunicação com API

### Funcionalidades UX
```typescript
// Formatação automática
formatarCPF(event) // 12345678901 → 123.456.789-01
formatarAltura(event) // 175 → 1.75m
formatarPeso(event) // 705 → 70.5kg

// Paginação
carregarPagina(page: number)
alterarTamanhoPagina(size: number)
```

### Layout Otimizado
1. **Pesquisar Pessoas** (primeiro)
2. **Lista Paginada** (segundo) 
3. **Formulário** (último)

---

## 🔧 Recursos Técnicos

### Validações
- **Frontend**: HTML5 + Angular validators
- **Backend**: Django validators + lógica customizada
- **Formato CPF**: Regex + máscara automática
- **Datas**: Não permite futuras
- **Ranges**: Altura 0.1-3.0m, Peso 0.1-500kg

### Cálculo Peso Ideal
```python
def calcular_peso_ideal(self):
    if self.sexo == 'M':
        return round((72.7 * self.altura) - 58, 2)
    elif self.sexo == 'F': 
        return round((62.1 * self.altura) - 44.7, 2)
```

### CORS Configurado
```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:4200",
    "http://localhost:4201"
]
```

---

## 📁 Estrutura do Projeto

```
├── pessoa_manager/          # Django settings
├── pessoas/                 # App principal
│   ├── models.py           # Modelo Pessoa
│   ├── dto.py              # Data Transfer Objects
│   ├── tasks.py            # Lógica de negócio
│   ├── services.py         # Camada de serviço
│   ├── views.py            # Controllers REST
│   ├── serializers.py      # Serializers DRF
│   └── management/commands/ # Seed command
├── frontend-angular/        # App Angular
│   ├── src/app/pessoas/    # Componente principal
│   ├── src/app/services/   # HTTP services
│   └── src/app/models/     # TypeScript interfaces
├── requirements.txt         # Dependências Python
└── README.md               # Esta documentação
```

---

## 🛠️ Tecnologias

- **Backend**: Django 5.2.5, Django REST Framework, psycopg2
- **Frontend**: Angular, TypeScript, Bootstrap CSS
- **Banco**: PostgreSQL
- **Arquitetura**: Clean Architecture, DTO Pattern, Service Layer

---

## 📈 Estatísticas do Sistema

- **15 pessoas de exemplo** com dados realistas
- **Paginação** com performance otimizada
- **Validação dupla** (frontend + backend)
- **Formatação automática** para melhor UX
- **Cálculos precisos** de peso ideal
- **Interface responsiva** para todos os dispositivos

---

## 🎯 Diferenciais Implementados

1. **Formatação Inteligente**: Usuário digita números, sistema formata automaticamente
2. **Paginação Avançada**: Controles intuitivos com informações detalhadas
3. **Arquitetura Limpa**: Separação clara de responsabilidades
4. **UX Otimizada**: Fluxo Pesquisar → Listar → Cadastrar
5. **Validação Robusta**: Prevenção de erros em todas as camadas
6. **Dados Realistas**: Seed com estatísticas variadas para demonstração

**Sistema completo, robusto e pronto para produção!**