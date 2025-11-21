echo "Instalando dependências..."
echo "Próximos passos:"
echo ""
echo "1. Iniciar MongoDB:"
echo "    mongod"
echo ""
echo "2. Ativar ambiente virtual:"
echo "    poetry shell"
echo ""
echo "3. Executar testes:"
echo "    poetry run pytest tests/ -v"
echo ""
echo "4. Iniciar servidor:"
echo "    poetry run uvicorn app.main:app --reload"
echo ""
echo "5. Acessar documentação:"
echo "    http://localhost:8000/docs"
echo ""


echo "Store API - Setup Rápido"
echo "========================="

if ! command -v poetry &> /dev/null; then
    echo "Poetry não está instalado"
    echo "Instale com: curl -sSL https://install.python-poetry.org | python3 -"
    exit 1
fi

echo "Poetry encontrado"

echo "Instalando dependências..."
poetry install
echo "Dependências instaladas"

if [ ! -f .env ]; then
    echo "Criando arquivo .env..."
    cp .env.example .env
    echo ".env criado"
else
    echo ".env já existe"
fi

echo "Próximos passos:"
echo "1. Iniciar MongoDB: mongod"
echo "2. Ativar ambiente virtual: poetry shell"
echo "3. Executar testes: poetry run pytest tests/ -v"
echo "4. Iniciar servidor: poetry run uvicorn app.main:app --reload"
echo "5. Acessar documentação: http://localhost:8000/docs"
