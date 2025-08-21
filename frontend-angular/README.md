# Frontend Angular - Sistema de Gerenciamento de Pessoas

Este é o frontend em Angular do Sistema de Gerenciamento de Pessoas, desenvolvido como parte do desafio técnico.

## Funcionalidades Implementadas

### Interface Web HTML5 ✅
- ✅ Formulário completo com todos os campos obrigatórios
- ✅ Validações HTML5 nativas
- ✅ Design responsivo e moderno
- ✅ Experiência de usuário intuitiva

### Botões Principais ✅
- ✅ **Incluir**: Cadastra nova pessoa
- ✅ **Alterar**: Atualiza dados de pessoa selecionada
- ✅ **Excluir**: Remove pessoa com confirmação
- ✅ **Pesquisar**: Lista todas as pessoas e pesquisa específica

### Botão Extra - Peso Ideal ✅
- ✅ **Calcular Peso Ideal**: Modal com resultado detalhado
- ✅ Fórmulas corretas por sexo
- ✅ Comparação com peso atual
- ✅ Interpretação do resultado

### Validações Frontend ✅
- ✅ Campos obrigatórios
- ✅ Formato de CPF (XXX.XXX.XXX-XX)
- ✅ Data de nascimento não futura
- ✅ Ranges de altura (0.1 - 3.0m) e peso (0.1 - 500kg)
- ✅ Validação em tempo real

### Recursos Extras ✅
- ✅ Pesquisa por ID e CPF
- ✅ Tabela com listagem completa
- ✅ Seleção de pessoa da tabela
- ✅ Estados de loading
- ✅ Mensagens de sucesso/erro
- ✅ Modal para peso ideal
- ✅ Design responsivo para mobile

## Tecnologias Utilizadas

- **Angular 20.2.0**
- **TypeScript**
- **HTML5** com validações nativas
- **CSS3** com Flexbox e Grid
- **HttpClient** para requisições REST
- **FormsModule** para formulários template-driven
- **CommonModule** para diretivas

## Estrutura do Projeto

```
src/
├── app/
│   ├── models/
│   │   └── pessoa.model.ts      # Interfaces TypeScript
│   ├── services/
│   │   └── pessoa.ts           # Serviço HTTP para API
│   ├── pessoas/
│   │   ├── pessoas.ts          # Componente principal
│   │   ├── pessoas.html        # Template HTML5
│   │   └── pessoas.css         # Estilos CSS
│   ├── app.config.ts           # Configuração da aplicação
│   ├── app.routes.ts           # Rotas
│   └── app.ts                  # Componente raiz
└── index.html                  # HTML principal
```

## Como Executar

### Pré-requisitos
- Node.js 18+
- Angular CLI
- Backend Django rodando em http://localhost:8000

### Instalação e Execução

1. **Navegue para a pasta do frontend:**
```bash
cd frontend-angular
```

2. **Instale as dependências:**
```bash
npm install
```

3. **Execute o servidor de desenvolvimento:**
```bash
ng serve
```

4. **Acesse a aplicação:**
```
http://localhost:4200
```

### Build para Produção

```bash
ng build --prod
```

## Funcionalidades da Interface

### Formulário Principal
- **Nome**: Campo texto obrigatório (máx 255 caracteres)
- **CPF**: Campo com validação de formato XXX.XXX.XXX-XX
- **Data de Nascimento**: Campo date que não aceita datas futuras
- **Sexo**: Select com opções Masculino/Feminino
- **Altura**: Campo numérico (0.1 a 3.0 metros)
- **Peso**: Campo numérico (0.1 a 500 kg)

### Botões de Ação
1. **Incluir**: Ativo quando formulário é válido
2. **Alterar**: Ativo quando pessoa está selecionada e formulário válido
3. **Excluir**: Ativo quando pessoa está selecionada
4. **Pesquisar**: Sempre ativo, lista todas as pessoas
5. **Calcular Peso Ideal**: Ativo quando pessoa está selecionada

### Área de Pesquisa
- **Por ID**: Campo numérico com botão de busca
- **Por CPF**: Campo texto com validação de formato

### Tabela de Resultados
- Lista todas as pessoas cadastradas
- Colunas: ID, Nome, CPF, Data Nasc., Sexo, Altura, Peso, Idade, Ações
- Botão "Selecionar" para escolher pessoa para edição
- Linha selecionada fica destacada

### Modal de Peso Ideal
- Mostra dados da pessoa
- Peso ideal calculado
- Diferença entre peso atual e ideal
- Interpretação do resultado (acima/abaixo/no peso ideal)

## Validações Implementadas

### Frontend (Tempo Real)
- Campos obrigatórios com feedback visual
- Formato CPF com regex
- Data máxima = hoje
- Ranges numéricos para altura e peso
- Estados invalid/valid nos campos

### Backend (Requisições)
- Todas as validações do Django
- Mensagens de erro específicas
- Tratamento de duplicatas (CPF)

## Integração com Backend

### Endpoints Utilizados
- `GET /api/pessoas/` - Listar todas
- `POST /api/pessoas/incluir/` - Incluir nova
- `GET /api/pessoas/{id}/` - Buscar por ID
- `PUT /api/pessoas/{id}/alterar/` - Alterar existente
- `DELETE /api/pessoas/{id}/excluir/` - Excluir
- `GET /api/pessoas/cpf/{cpf}/` - Buscar por CPF
- `POST /api/pessoas/{id}/peso-ideal/` - Calcular peso ideal

### Tratamento de Erros
- Loading states durante requisições
- Mensagens de erro amigáveis
- Timeout de mensagens (5 segundos)
- Fallback para erros de rede

## Recursos de UX/UI

### Design Responsivo
- Layout adaptável para desktop/tablet/mobile
- Formulário em colunas no desktop, empilhado no mobile
- Tabela com scroll horizontal em telas pequenas

### Estados Visuais
- Loading indicators
- Campos com estado invalid/valid
- Botões desabilitados quando apropriado
- Linha selecionada destacada na tabela

### Feedback ao Usuário
- Mensagens de sucesso/erro
- Confirmação antes de excluir
- Modal informativo para peso ideal
- Validações em tempo real

## Scripts Disponíveis

```bash
# Desenvolvimento
ng serve

# Build
ng build

# Testes
ng test

# Linting
ng lint

# Análise de bundle
ng build --stats-json
npx webpack-bundle-analyzer dist/frontend-angular/stats.json
```

## Configuração da API

A URL base da API está configurada em `src/app/services/pessoa.ts`:

```typescript
private readonly API_BASE = 'http://localhost:8000/api/pessoas/';
```

Para alterar para produção, modifique esta URL.

## Próximos Passos

1. **Testes Unitários**: Implementar testes para componentes e serviços
2. **Testes E2E**: Testes de integração com Cypress/Protractor
3. **PWA**: Transformar em Progressive Web App
4. **Internacionalização**: Suporte a múltiplos idiomas
5. **Autenticação**: Sistema de login/logout
6. **Paginação**: Para listas grandes
7. **Cache**: Implementar cache das requisições
8. **Offline**: Suporte offline com service workers

## Suporte

Para problemas com o frontend:
1. Verifique se o backend está rodando
2. Confirme que a URL da API está correta
3. Verifique o console do navegador para erros
4. Teste os endpoints diretamente com Postman