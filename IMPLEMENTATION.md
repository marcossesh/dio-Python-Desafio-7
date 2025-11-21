# Store API - TDD Implementation

Esta é a implementação completa do desafio proposto no README.md

## Desafio Implementado

### 1. Create - Exceção de Inserção
- Implementado em `app/exceptions.py`: Classe `InsertionError`
- Capturada na controller em `app/controllers/__init__.py`
- Retorna status 500 com mensagem amigável ao usuário

### 2. Update (PATCH) - Not Found Exception
- Implementado em `app/exceptions.py`: Classe `ProductNotFoundError`
- Capturada na controller para PATCH e PUT
- Atualiza `updated_at` automaticamente com hora atual
- Permite customizar `updated_at` se enviado na requisição
- Retorna status 404 quando produto não encontrado

### 3. Filtros de Preço
- Filtro implementado em `app/usecases/__init__.py`
- Endpoint GET /products aceita parâmetros:
  - `price_min`: Preço mínimo (filtro price > price_min)
  - `price_max`: Preço máximo (filtro price < price_max)
- Exemplo: `GET /products?price_min=5000&price_max=8000`

## Estrutura do Projeto

```
desafio-API/
├── app/
│   ├── __init__.py
│   ├── config.py              # Configurações da aplicação
│   ├── database.py            # Conexão com MongoDB
│   ├── exceptions.py          # Exceções customizadas
│   ├── main.py                # Aplicação FastAPI principal
│   ├── schemas/
│   │   └── __init__.py        # Schemas Pydantic
│   ├── usecases/
│   │   └── __init__.py        # Lógica de negócio
│   └── controllers/
│       └── __init__.py        # Routes/Controllers
├── tests/
│   ├── test_schemas.py        # Testes de schemas
│   ├── test_exceptions.py     # Testes de exceções
│   ├── test_usecases.py       # Testes de usecases (lógica)
│   └── test_controllers.py    # Testes de integração
├── conftest.py                # Configuração pytest
├── pytest.ini                 # Configuração pytest
├── pyproject.toml             # Dependências Poetry
└── .env.example               # Variáveis de ambiente
```

## Como Usar

### 1. Preparar Ambiente

```bash
# Instalar Poetry (se não tiver)
curl -sSL https://install.python-poetry.org | python3 -

# Criar ambiente virtual e instalar dependências
poetry install

# Ativar ambiente virtual
poetry shell
```

### 2. Configurar Banco de Dados

```bash
# Criar arquivo .env
cp .env.example .env

# Iniciar MongoDB (certifique-se que MongoDB está instalado)
mongod
```

### 3. Executar Testes

```bash
# Todos os testes
poetry run pytest

# Com cobertura
poetry run pytest --cov=app tests/

# Teste específico
poetry run pytest tests/test_schemas.py -v
```

### 4. Executar Aplicação

```bash
# Iniciar servidor
poetry run uvicorn app.main:app --reload

# Acessar documentação interativa
# http://localhost:8000/docs
```

## Exemplos de Requisições

### Criar Produto

```bash
curl -X POST "http://localhost:8000/products" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Notebook Premium",
    "description": "Notebook de alta performance",
    "price": 6500.00,
    "quantity": 5
  }'
```

### Listar Produtos (sem filtro)

```bash
curl -X GET "http://localhost:8000/products"
```

### Listar Produtos com Filtro de Preço

```bash
# Produtos com preço entre 5000 e 8000
curl -X GET "http://localhost:8000/products?price_min=5000&price_max=8000"
```

### Obter Produto Específico

```bash
curl -X GET "http://localhost:8000/products/{product_id}"
```

### Atualizar Produto (PUT)

```bash
curl -X PUT "http://localhost:8000/products/{product_id}" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Notebook Premium Plus",
    "price": 7000.00
  }'
```

### Atualizar Parcialmente (PATCH)

```bash
curl -X PATCH "http://localhost:8000/products/{product_id}" \
  -H "Content-Type: application/json" \
  -d '{
    "price": 7500.00
  }'
```

### Deletar Produto

```bash
curl -X DELETE "http://localhost:8000/products/{product_id}"
```

## Testando os Requisitos

### Requirement 1: Exceção de Inserção (Create)

A controller em `app/controllers/__init__.py` mapeia a exceção `InsertionError`:

```python
@router.post("", response_model=ProductSchema, status_code=status.HTTP_201_CREATED)
async def create_product(product: ProductSchema):
    try:
        return await product_usecase.create(product)
    except InsertionError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=e.message
        )
```

### Requirement 2: Not Found Exception (Update/Patch)

A controller retorna 404 quando produto não existe:

```python
@router.patch("/{product_id}", response_model=ProductSchema, status_code=status.HTTP_200_OK)
async def patch_product(product_id: str, update_data: ProductUpdateSchema):
    try:
        return await product_usecase.update(product_id, update_data)
    except ProductNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=e.message
        )
```

O `updated_at` é atualizado automaticamente:

```python
update_dict["updated_at"] = update_data.updated_at or datetime.utcnow()
```

### Requirement 3: Filtro de Preço

O endpoint lista produtos com filtro de preço:

```python
@router.get("", response_model=List[ProductSchema], status_code=status.HTTP_200_OK)
async def list_products(
    skip: int = 0,
    limit: int = 10,
    price_min: Optional[float] = None,
    price_max: Optional[float] = None
):
    return await product_usecase.list(skip=skip, limit=limit, price_min=price_min, price_max=price_max)
```

## Conceitos de TDD Aplicados

- **Testes de Schemas**: Validação de dados com Pydantic
- **Testes de Exceções**: Tratamento de erros
- **Testes de Usecases**: Lógica de negócio isolada
- **Testes de Integração**: Controllers com endpoints

## 🔗 Dependências

- **FastAPI**: Framework web async Python
- **Motor**: Driver assíncrono MongoDB
- **Pydantic**: Validação de dados
- **Pytest**: Framework de testes
- **HTTPx**: Cliente HTTP para testes

## Referências Úteis

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Motor Documentation](https://motor.readthedocs.io/)
- [MongoDB Documentation](https://docs.mongodb.com/)
