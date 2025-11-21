# Índice Completo do Projeto

## Documentação Principal

| Arquivo | Descrição |
|---------|-----------|
| **START.md** | Comece por aqui! Quick start e exemplos |
| **DESAFIO.md** | Especificação completa dos 3 requisitos |
| **IMPLEMENTATION.md** | Guia técnico de implementação |
| **README.md** | Original do DIO com teoria de TDD |

---

## Estrutura de Diretórios

### `/app` - Código Principal da Aplicação

```
app/
├── __init__.py                      # Inicialização do pacote
├── main.py                          # Aplicação FastAPI (startup/shutdown)
├── config.py                        # Configurações (settings, env)
├── database.py                      # Conexão MongoDB (motor)
├── exceptions.py                    # Exceções customizadas
│   ├── InsertionError              # Requisito 1: CREATE
│   └── ProductNotFoundError         # Requisito 2: UPDATE/PATCH
│
├── schemas/                         # Validação de dados (Pydantic)
│   └── __init__.py
│       ├── ProductSchema           # Schema principal do produto
│       └── ProductUpdateSchema     # Schema para atualização
│
├── usecases/                        # Lógica de negócio
│   └── __init__.py
│       ├── create()                # Criar produto (com exceção)
│       ├── list()                  # Listar com filtro de preço
│       ├── get()                   # Obter um produto
│       ├── update()                # Atualizar com updated_at
│       └── delete()                # Deletar produto
│
└── controllers/                     # Rotas FastAPI
    └── __init__.py
        ├── POST /products          # Criar (mapeia InsertionError)
        ├── GET /products           # Listar com filtro preço_min/max
        ├── GET /products/{id}      # Obter um
        ├── PUT /products/{id}      # Atualizar (PUT)
        ├── PATCH /products/{id}    # Atualizar (PATCH - mapeia Not Found)
        └── DELETE /products/{id}   # Deletar (mapeia Not Found)
```

### `/tests` - Testes Pytest

```
tests/
├── test_quick.py           COMECE AQUI!
│   ├── test_req1_create_insertion_error()
│   ├── test_req2_update_not_found_error()
│   ├── test_req2_updated_at_automatic()
│   ├── test_req2_updated_at_custom()
│   ├── test_req3_price_filter_query()
│   └── test_all_requirements_summary()
│
├── test_schemas.py         # Testes de Pydantic schemas
├── test_exceptions.py      # Testes de exceções
├── test_usecases.py        # Testes de lógica (ProductUseCase)
├── test_controllers.py     # Testes de endpoints HTTP
└── test_integration.py     # Testes de integração completos
```

---

## Matriz de Requisitos vs Arquivos

### Requisito 1: CREATE - Exceção de Inserção

| Componente | Arquivo | Método |
|-----------|---------|--------|
| Exceção | `app/exceptions.py` | `InsertionError` |
| Lógica | `app/usecases/__init__.py` | `create()` com try/except |
| Controller | `app/controllers/__init__.py` | `@router.post()` |
| Teste | `tests/test_quick.py` | `test_req1_create_insertion_error()` |

**HTTP Response**: 500 Internal Server Error com mensagem

---

### Requisito 2: UPDATE (PATCH) - Not Found Exception

| Componente | Arquivo | Método |
|-----------|---------|--------|
| Exceção | `app/exceptions.py` | `ProductNotFoundError` |
| Schema | `app/schemas/__init__.py` | `ProductUpdateSchema` |
| Lógica | `app/usecases/__init__.py` | `update()` com Not Found |
| Auto updated_at | `app/usecases/__init__.py` | `update_dict["updated_at"] = datetime.utcnow()` |
| Custom updated_at | `app/schemas/__init__.py` | `updated_at: Optional[datetime]` |
| Controller | `app/controllers/__init__.py` | `@router.patch()` |
| Teste | `tests/test_quick.py` | `test_req2_*()` (3 testes) |

**HTTP Response**: 
- 200 OK (sucesso)
- 404 Not Found (produto não existe)

---

### Requisito 3: FILTROS - Filtro de Preço

| Componente | Arquivo | Método |
|-----------|---------|--------|
| Query | `app/usecases/__init__.py` | `list()` com `$gt`, `$lt` |
| Controller | `app/controllers/__init__.py` | `@router.get()` com params |
| Parâmetros | `app/controllers/__init__.py` | `price_min`, `price_max` |
| Teste | `tests/test_quick.py` | `test_req3_price_filter_query()` |

**Filtro MongoDB**: `{price: {$gt: 5000, $lt: 8000}}`

---

## 🔑 Arquivos de Configuração

| Arquivo | Propósito |
|---------|-----------|
| `pyproject.toml` | Dependências Poetry |
| `pytest.ini` | Configuração Pytest |
| `conftest.py` | Fixtures Pytest |
| `.env.example` | Variáveis de ambiente |
| `.gitignore` | Arquivos ignorados |
| `setup.sh` | Script de setup rápido |

---

## Arquivos Auxiliares

| Arquivo | Descrição |
|---------|-----------|
| `examples.py` | Exemplos de uso em Python |
| `IMPLEMENTATION.md` | Guia técnico completo |
| `DESAFIO.md` | Especificação dos requisitos |
| `START.md` | Quick start |
| `INDEX.md` | Este arquivo |

---

## Como Executar

### Ver Exemplos
```bash
poetry run python examples.py
```

### Rodar Testes Rápidos (Requisitos)
```bash
poetry run pytest tests/test_quick.py -v
```

### Rodar Todos os Testes
```bash
poetry run pytest tests/ -v
```

### Iniciar Servidor
```bash
poetry run uvicorn app.main:app --reload
```

---

## Contagem de Linhas

- **Total de arquivos**: 20+
- **Linhas de código**: ~800+
- **Linhas de testes**: ~500+
- **Linhas de documentação**: ~1000+

---

## Checklist de Implementação

- [x] Estrutura de pastas criada
- [x] `app/exceptions.py` - 2 exceções
- [x] `app/schemas/__init__.py` - 2 schemas
- [x] `app/usecases/__init__.py` - 5 métodos
- [x] `app/controllers/__init__.py` - 6 endpoints
- [x] `tests/test_quick.py` - 5 testes rápidos
- [x] `tests/test_integration.py` - 11 testes
- [x] `tests/test_schemas.py` - 4 testes
- [x] `tests/test_exceptions.py` - 2 testes
- [x] `tests/test_usecases.py` - 6 testes
- [x] `tests/test_controllers.py` - 4 testes
- [x] `pyproject.toml` - Dependências
- [x] `pytest.ini` - Configuração
- [x] `conftest.py` - Fixtures
- [x] Documentação completa
- [x] Exemplos de uso

---

## Conceitos Implementados

- **TDD** - Test Driven Development
- **FastAPI** - Framework assíncrono
- **MongoDB** - Banco de dados NoSQL
- **Motor** - Driver assíncrono MongoDB
- **Pydantic** - Validação de dados
- **Pytest** - Framework de testes
- **Async/Await** - Programação assíncrona
- **Tratamento de Exceções** - Custom exceptions
- **Arquitetura em Camadas** - Schemas, Usecases, Controllers
- **Filtros MongoDB** - $gt, $lt operators

---

## Próximas Leituras Recomendadas

1. **START.md** - Para começar rapidinho
2. **DESAFIO.md** - Para entender os requisitos em detalhe
3. **IMPLEMENTATION.md** - Para detalhes técnicos
4. **tests/test_quick.py** - Para ver os testes rodando
5. **examples.py** - Para exemplos práticos

---

## 🔗 Úteis

- FastAPI Docs: http://localhost:8000/docs
- Pytest: `poetry run pytest tests/ -v`
- Cobertura: `poetry run pytest --cov=app tests/`
- Setup: `bash setup.sh`

---

**Projeto Completo!**

Todos os 3 requisitos foram implementados, testados e documentados conforme especificado no desafio.
