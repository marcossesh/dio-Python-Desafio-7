# Arquitetura do Projeto

## Fluxo de Requisições

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         CLIENT (Postman/Browser)                         │
└────────────────────┬────────────────────────────────────────────────────┘
                     │ HTTP Request
                     ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                    CONTROLLER (app/controllers)                          │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │ @router.post("/products") - CREATE                              │  │
│  │ @router.get("/products") - LIST (with filters)                  │  │
│  │ @router.patch("/products/{id}") - UPDATE                        │  │
│  │ @router.delete("/products/{id}") - DELETE                       │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                          │                                              │
│            Exception Handler (try/except)                               │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │ InsertionError → HTTPException (500)                            │  │
│  │ ProductNotFoundError → HTTPException (404)                       │  │
│  └──────────────────────────────────────────────────────────────────┘  │
└────────┬───────────────────────────────────────────────────────────────┘
         │ Delega para
         ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                    USECASE (app/usecases)                               │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │ ProductUseCase.create(product)                                  │  │
│  │ ProductUseCase.list(skip, limit, price_min, price_max)          │  │
│  │ ProductUseCase.get(product_id)                                   │  │
│  │ ProductUseCase.update(product_id, update_data)                   │  │
│  │ ProductUseCase.delete(product_id)                                │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                          │                                              │
│                    Validação & Regras                                   │
│                    Lança exceções customizadas                          │
└────────┬───────────────────────────────────────────────────────────────┘
         │ Query/Manipulação de dados
         ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                     DATABASE (app/database)                              │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │ Motor AsyncIOMotorClient                                        │  │
│  │ MongoDB Collections:                                            │  │
│  │  - db.products.insert_one()                                    │  │
│  │  - db.products.find({price: {$gt, $lt}})                       │  │
│  │  - db.products.find_one_and_update()                           │  │
│  │  - db.products.delete_one()                                    │  │
│  └──────────────────────────────────────────────────────────────────┘  │
└────────┬───────────────────────────────────────────────────────────────┘
         │ Data persistence
         ▼
    [ MongoDB ]
```

## Fluxo de Dados

```
CREATE Product
═══════════════════════════════════════════════════════════════════════════

POST /products
    │
    ├─→ Schema Validation (Pydantic)
    │    ├─ name: str (required)
    │    ├─ description: str (required)
    │    ├─ price: float (required)
    │    ├─ quantity: int (required)
    │    └─ created_at/updated_at: auto-generated
    │
    ├─→ ProductUseCase.create()
    │    ├─ Try: Insert into MongoDB
    │    └─ Catch: Raise InsertionError
    │
    └─→ Controller Exception Handler
         ├─ InsertionError → 500 HTTP
         └─ Success → 201 HTTP + Product


UPDATE Product (PATCH)
═══════════════════════════════════════════════════════════════════════════

PATCH /products/{id}
    │
    ├─→ Schema Validation (Pydantic)
    │    ├─ All fields optional
    │    └─ updated_at: Optional[datetime]
    │
    ├─→ ProductUseCase.update()
    │    ├─ Convert product_id to ObjectId
    │    ├─ Prepare update data
    │    ├─ Set updated_at = provided OR utcnow()
    │    ├─ MongoDB find_one_and_update()
    │    └─ Catch: Raise ProductNotFoundError if not found
    │
    └─→ Controller Exception Handler
         ├─ ProductNotFoundError → 404 HTTP
         └─ Success → 200 HTTP + Updated Product


LIST Products with FILTER
═══════════════════════════════════════════════════════════════════════════

GET /products?price_min=5000&price_max=8000
    │
    ├─→ Query Parameters
    │    ├─ skip: int = 0
    │    ├─ limit: int = 10
    │    ├─ price_min: Optional[float]
    │    └─ price_max: Optional[float]
    │
    ├─→ ProductUseCase.list()
    │    ├─ Build MongoDB query:
    │    │   ├─ If price_min → add {$gt: price_min}
    │    │   └─ If price_max → add {$lt: price_max}
    │    │
    │    ├─ Final query: {price: {$gt: 5000, $lt: 8000}}
    │    └─ MongoDB find().skip().limit()
    │
    └─→ Controller
         └─ Success → 200 HTTP + [Products]
```

## Estrutura de Camadas

```
┌─────────────────────────────────────────────────────────────────────┐
│                      FASTAPI APPLICATION                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │ CONTROLLER / ROUTES (app/controllers)                        │  │
│  │ ─ HTTP Request/Response                                      │  │
│  │ ─ Exception Mapping                                          │  │
│  │ ─ Status Codes (201, 200, 404, 500)                         │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                           ▲                                         │
│                           │ Uses                                    │
│  ┌────────────────────────┴──────────────────────────────────────┐ │
│  │ USECASE / BUSINESS LOGIC (app/usecases)                      │ │
│  │ ─ create/read/update/delete operations                       │ │
│  │ ─ Data validation & rules                                    │ │
│  │ ─ Exception raising                                          │ │
│  │ ─ MongoDB queries                                            │ │
│  └────────────────────────────────────────────────────────────┬─┘ │
│                                                               │    │
│                                                               ▼    │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │ SCHEMAS / VALIDATION (app/schemas)                           │  │
│  │ ─ ProductSchema                                              │  │
│  │ ─ ProductUpdateSchema                                        │  │
│  │ ─ Pydantic validation                                        │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │ EXCEPTIONS (app/exceptions)                                  │  │
│  │ ─ InsertionError                                             │  │
│  │ ─ ProductNotFoundError                                       │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │ DATABASE (app/database)                                      │  │
│  │ ─ Motor AsyncIOMotorClient                                   │  │
│  │ ─ MongoDB connection management                              │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                      │
└────────────────────┬────────────────────────────────────────────────┘
                     │ Connection
                     ▼
             ┌──────────────────┐
             │    MONGODB       │
             │   (Collections)  │
             │   (Queries)      │
             └──────────────────┘
```

## Teste de Integração - Fluxo Completo

```
┌─────────────────────────────────────────────────────────────────────────┐
│                   TESTE: test_quick.py                                  │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  test_req1_create_insertion_error()                                  │
│     └─ Testa: InsertionError é capturada                               │
│                                                                          │
│  test_req2_update_not_found_error()                                  │
│     └─ Testa: ProductNotFoundError é capturada                         │
│                                                                          │
│  test_req2_updated_at_automatic()                                    │
│     └─ Testa: updated_at atualiza automaticamente                       │
│                                                                          │
│  test_req2_updated_at_custom()                                       │
│     └─ Testa: updated_at pode ser customizado                           │
│                                                                          │
│  test_req3_price_filter_query()                                      │
│     └─ Testa: Filtro de preço funciona (5000 < price < 8000)           │
│                                                                          │
│  test_all_requirements_summary()                                     │
│     └─ Resumo de todos os requisitos                                    │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

## Mapeamento de Status HTTP

```
┌─────────────────────────────────────────────────────────────────────┐
│                    HTTP Status Code Mapping                         │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  201 Created          │ POST /products (sucesso)                    │
│  200 OK               │ GET /products, PUT, PATCH (sucesso)         │
│  204 No Content       │ DELETE (sucesso - sem body)                 │
│                       │                                             │
│  400 Bad Request      │ Validação Pydantic falhou                   │
│  404 Not Found        │ ProductNotFoundError (PATCH, PUT, DELETE)   │
│  500 Internal Error   │ InsertionError (CREATE)                     │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

## Modelo de Dados

```
Product (MongoDB Document)
{
  "_id": ObjectId,
  "name": string,
  "description": string,
  "price": float,
  "quantity": integer,
  "created_at": datetime,
  "updated_at": datetime
}

Índices recomendados:
- db.products.createIndex({price: 1})  # Para filtros de preço
```

## Fluxo de Testes TDD

```
┌─────────────────────────────────────────────────────────────────┐
│              TDD Cycle (Red-Green-Refactor)                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  1. RED: Escrever teste que falha                               │
│     └─ test_req1_create_insertion_error()                       │
│                                                                  │
│  2. GREEN: Implementar código mínimo                            │
│     └─ class InsertionError                                     │
│     └─ try/except no create()                                   │
│     └─ mapear na controller                                     │
│                                                                  │
│  3. REFACTOR: Melhorar o código                                 │
│     └─ Add documentação                                         │
│     └─ Add type hints                                           │
│     └─ Validar edge cases                                       │
│                                                                  │
│  4. REPEAT para Requisito 2 e 3                                 │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```
