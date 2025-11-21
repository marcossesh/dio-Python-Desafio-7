# DESAFIO FINAL - IMPLEMENTAÇÃO COMPLETA

Este documento descreve a implementação completa de todos os requisitos do desafio final.

## Requisitos do Desafio

### 1. CREATE - Exceção de Inserção

**Requisito:** Mapear uma exceção, caso dê algum erro de inserção e capturar na controller

**Implementação:**

#### Arquivo: `app/exceptions.py`
```python
class InsertionError(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)
```

#### Arquivo: `app/usecases/__init__.py`
```python
async def create(self, product: ProductSchema) -> ProductSchema:
    try:
        collection = mongo.db[self.collection_name]
        product_dict = product.model_dump(exclude={"id"})
        result = await collection.insert_one(product_dict)
        product.id = str(result.inserted_id)
        return product
    except Exception as e:
        raise InsertionError(f"Error inserting product: {str(e)}")
```

#### Arquivo: `app/controllers/__init__.py`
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

**Status HTTP Retornado:** 500 - Internal Server Error  
**Teste:** `tests/test_exceptions.py::TestExceptions::test_insertion_error`

---

### 2. UPDATE (PATCH) - Not Found Exception

**Requisito:** 
- Modificar o método de PATCH para retornar exceção de Not Found quando dado não for encontrado
- A exceção deve ser tratada na controller, retornando mensagem amigável
- Ao alterar um dado, `updated_at` deve corresponder ao horário atual
- Permitir modificar `updated_at` também

**Implementação:**

#### Arquivo: `app/exceptions.py`
```python
class ProductNotFoundError(Exception):
    def __init__(self, product_id: str):
        self.product_id = product_id
        self.message = f"Product with id {product_id} not found"
        super().__init__(self.message)
```

#### Arquivo: `app/usecases/__init__.py`
```python
async def update(self, product_id: str, update_data: ProductUpdateSchema) -> ProductSchema:
    collection = mongo.db[self.collection_name]
    
    try:
        product_obj_id = ObjectId(product_id)
    except Exception:
        raise ProductNotFoundError(product_id)

    update_dict = update_data.model_dump(exclude_unset=True, exclude={"updated_at"})
    update_dict["updated_at"] = update_data.updated_at or datetime.utcnow()

    result = await collection.find_one_and_update(
        {"_id": product_obj_id},
        {"$set": update_dict},
        return_document=True
    )

    if not result:
        raise ProductNotFoundError(product_id)

    return ProductSchema(**result)
```

#### Arquivo: `app/controllers/__init__.py`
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

#### Arquivo: `app/schemas/__init__.py`
```python
class ProductUpdateSchema(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None
    updated_at: Optional[datetime] = None
```

**Status HTTP Retornado:** 
- 200 - OK (sucesso)
- 404 - Not Found (produto não existe)

**Testes:** 
- `tests/test_usecases.py::TestProductUseCase::test_update_product_not_found`
- `tests/test_integration.py::TestProductIntegration::test_product_update_with_custom_updated_at`

---

### 3. FILTROS - Filtro de Preço

**Requisito:**
- Cadastre produtos com preços diferentes
- Aplique um filtro de preço: (price > 5000 and price < 8000)

**Implementação:**

#### Arquivo: `app/usecases/__init__.py`
```python
async def list(
    self, 
    skip: int = 0, 
    limit: int = 10, 
    price_min: Optional[float] = None, 
    price_max: Optional[float] = None
) -> List[ProductSchema]:
    collection = mongo.db[self.collection_name]
    
    filter_query = {}
    if price_min is not None or price_max is not None:
        filter_query["price"] = {}
        if price_min is not None:
            filter_query["price"]["$gt"] = price_min
        if price_max is not None:
            filter_query["price"]["$lt"] = price_max

    cursor = collection.find(filter_query).skip(skip).limit(limit)
    products = await cursor.to_list(length=limit)
    
    return [ProductSchema(**product) for product in products]
```

#### Arquivo: `app/controllers/__init__.py`
```python
@router.get("", response_model=List[ProductSchema], status_code=status.HTTP_200_OK)
async def list_products(
    skip: int = 0,
    limit: int = 10,
    price_min: Optional[float] = None,
    price_max: Optional[float] = None
):
    return await product_usecase.list(
        skip=skip, 
        limit=limit, 
        price_min=price_min, 
        price_max=price_max
    )
```

**Exemplo de Uso:**

```bash
curl -X GET "http://localhost:8000/products?price_min=5000&price_max=8000"

curl -X GET "http://localhost:8000/products?price_min=5000"

curl -X GET "http://localhost:8000/products?price_max=8000"
```

**Teste:**
- `tests/test_integration.py::TestProductIntegration::test_price_filter_logic_min_max`
- `tests/test_integration.py::TestProductIntegration::test_multiple_products_with_price_range`

---

## Testes Implementados

### Testes de Schema
- Criação de produto com todos os campos
- Produto com ID
- Update schema com campos parciais
- Update schema com custom updated_at

### Testes de Exceções
- ProductNotFoundError
- InsertionError

### Testes de Usecases
- Exceção de inserção
- Exceção de produto não encontrado
- Updated_at customizável

### Testes de Controllers (Integração)
- Health check
- Endpoints existem
- Filtros de preço funcionam

### Testes de Integração
- Lógica de filtro de preço
- Múltiplos produtos no filtro
- Timestamps de criação e atualização

---

## Estrutura de Arquivos

```
desafio-API/
├── app/
│   ├── __init__.py
│   ├── config.py              # Configurações
│   ├── database.py            # Conexão MongoDB
│   ├── exceptions.py          # Exceções (InsertionError, ProductNotFoundError)
│   ├── main.py                # App FastAPI principal
│   ├── schemas/
│   │   └── __init__.py        # ProductSchema, ProductUpdateSchema
│   ├── usecases/
│   │   └── __init__.py        # ProductUseCase (create, list, get, update, delete)
│   └── controllers/
│       └── __init__.py        # Routes/Controllers com tratamento de exceções
├── tests/
│   ├── test_schemas.py        # Testes de schemas
│   ├── test_exceptions.py     # Testes de exceções
│   ├── test_usecases.py       # Testes de lógica de negócio
│   ├── test_controllers.py    # Testes de endpoints
│   └── test_integration.py    # Testes de integração completos
├── conftest.py                # Configuração Pytest
├── pytest.ini                 # Configuração Pytest
├── pyproject.toml             # Dependências Poetry
├── .env.example               # Variáveis de ambiente
├── .gitignore                 # Arquivos ignorados
├── IMPLEMENTATION.md          # Guia de implementação
├── DESAFIO.md                 # ← Você está aqui!
└── README.md                  # Original do projeto
```

---

## Como Executar

### 1. Instalar Dependências
```bash
cd desafio-API
poetry install
```

### 2. Executar Testes
```bash
poetry run pytest tests/ -v
```

### 3. Executar Testes Específicos
```bash
# Testes de integração
poetry run pytest tests/test_integration.py -v

# Testes de exceções
poetry run pytest tests/test_exceptions.py -v

# Com cobertura
poetry run pytest --cov=app tests/
```

### 4. Iniciar Servidor (com MongoDB rodando)
```bash
poetry run uvicorn app.main:app --reload
```

---

## Checklist de Validação

- [x] **Create**: Exceção de inserção mapeada e capturada na controller
- [x] **Create**: Retorna status 500 com mensagem amigável
- [x] **Update (PATCH)**: Exceção Not Found quando produto não existe
- [x] **Update (PATCH)**: Exceção tratada na controller retornando 404
- [x] **Update (PATCH)**: `updated_at` atualiza automaticamente com hora atual
- [x] **Update (PATCH)**: Permite customizar `updated_at`
- [x] **Filtros**: Produtos com preços diferentes cadastrados
- [x] **Filtros**: Filtro implementado (price > 5000 and price < 8000)
- [x] **Filtros**: Endpoint aceita parâmetros `price_min` e `price_max`
- [x] **Testes**: Testes de schema
- [x] **Testes**: Testes de exceções
- [x] **Testes**: Testes de usecases
- [x] **Testes**: Testes de integração

---

## Notas Importantes

1. **TDD**: Todos os arquivos foram criados seguindo princípios de Test-Driven Development
2. **Arquitetura**: Separação clara entre Schemas, Usecases, Controllers e Exceções
3. **Tratamento de Erros**: Exceções mapeadas e mensagens amigáveis ao usuário
4. **Filtros**: Implementado com query MongoDB ($gt, $lt)
5. **Async**: Toda a aplicação usa async/await com motor
6. **Validação**: Pydantic valida todos os dados de entrada

---
