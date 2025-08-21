@echo off
echo ========================================
echo CONFIGURACAO DO BANCO POSTGRESQL
echo ========================================

echo.
echo 1. Testando instalacao do PostgreSQL...
set PGPATH=""
if exist "C:\Program Files\PostgreSQL\16\bin\psql.exe" set PGPATH="C:\Program Files\PostgreSQL\16\bin"
if exist "C:\Program Files\PostgreSQL\15\bin\psql.exe" set PGPATH="C:\Program Files\PostgreSQL\15\bin"
if exist "C:\Program Files\PostgreSQL\14\bin\psql.exe" set PGPATH="C:\Program Files\PostgreSQL\14\bin"

if %PGPATH%=="" (
    echo ERRO: PostgreSQL nao encontrado!
    echo.
    echo Por favor, instale o PostgreSQL primeiro:
    echo 1. Acesse: https://www.enterprisedb.com/downloads/postgres-postgresql-downloads
    echo 2. Baixe PostgreSQL 16.x para Windows
    echo 3. Instale com senha 'admin' para o usuario postgres
    echo 4. Execute este script novamente
    pause
    exit /b 1
)

echo PostgreSQL encontrado em %PGPATH%

echo.
echo 2. Criando banco de dados 'pessoa_manager'...
%PGPATH%\createdb.exe -h localhost -p 5432 -U postgres pessoa_manager
if %ERRORLEVEL% neq 0 (
    echo.
    echo AVISO: Erro ao criar banco (pode ja existir)
    echo Continuando...
)

echo.
echo 3. Executando migrations do Django...
python manage.py makemigrations
python manage.py migrate

echo.
echo 4. Testando conexao...
python manage.py check --database default

echo.
echo 5. Populando banco com dados de exemplo...
python manage.py seed_pessoas --clear

echo.
echo 6. Criando superusuario Django (opcional)...
echo Para criar um superusuario, execute:
echo python manage.py createsuperuser

echo.
echo ========================================
echo CONFIGURACAO CONCLUIDA!
echo ========================================
echo.
echo Para iniciar o servidor Django:
echo python manage.py runserver
echo.
echo Para iniciar o frontend Angular:
echo cd frontend-angular
echo npm start
echo.
pause