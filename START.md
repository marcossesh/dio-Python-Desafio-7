# Store API - Desafio TDD Completo

Implementação completa do desafio de TDD com FastAPI + MongoDB + Pytest

## Quick Start

### 1. Preparar Ambiente
```bash
# Instalar Poetry (se não tiver)
curl -sSL https://install.python-poetry.org | python3 -

# Dentro da pasta do projeto
poetry install
poetry shell
```

### 2. Configurar Banco de Dados
```bash
# Criar .env
cp .env.example .env

# Iniciar MongoDB (abrir outro terminal)
mongod
```

### 3. Executar Testes Rápidos
```bash
```bash
poetry run pytest tests/test_quick.py -v
```

# Todos os testes
poetry run pytest tests/ -v

# Com cobertura
poetry run pytest --cov=app tests/
```

### 4. Iniciar Servidor
```bash
poetry run uvicorn app.main:app --reload
# Acessar: http://localhost:8000/docs
```

---

## Requisitos Implementados

### 1. CREATE - Exceção de Inserção
- **Arquivo**: `app/exceptions.py` + `app/controllers/__init__.py`
- **Status HTTP**: 500 Internal Server Error
- **Teste**: `tests/test_quick.py::TestQuickValidation::test_req1_create_insertion_error`

### 2. UPDATE (PATCH) - Not Found Exception
- **Arquivo**: `app/exceptions.py` + `app/controllers/__init__.py`
- **Status HTTP**: 404 Not Found
- **Features**:
  - `updated_at` atualiza automaticamente
  - `updated_at` pode ser customizado
- **Teste**: `tests/test_quick.py::TestQuickValidation::test_req2_update_not_found_error`

### 3. FILTROS - Filtro de Preço
- **Arquivo**: `app/usecases/__init__.py`
- **Filtro**: `price > 5000 AND price < 8000`
- **Endpoint**: `GET /products?price_min=5000&price_max=8000`
- **Teste**: `tests/test_quick.py::TestQuickValidation::test_req3_price_filter_query`

---

## Estrutura do Projeto

```
desafio-API/
├── app/
│   ├── schemas/          # Schemas Pydantic (validação)
│   ├── usecases/         # Lógica de negócio
│   ├── controllers/      # Rotas FastAPI
│   ├── exceptions.py     # Exceções customizadas
│   ├── database.py       # Conexão MongoDB
│   ├── config.py         # Configurações
│   └── main.py          # App FastAPI
├── tests/
│   ├── test_quick.py        # Testes dos requisitos
│   ├── test_integration.py  # Testes de integração
│   ├── test_schemas.py      # Testes de schemas
│   ├── test_usecases.py     # Testes de lógica
│   ├── test_controllers.py  # Testes de endpoints
│   └── test_exceptions.py   # Testes de exceções
├── DESAFIO.md           # Documentação completa dos requisitos
├── IMPLEMENTATION.md    # Guia de implementação detalhado
├── pyproject.toml       # Dependências Poetry
└── README.md           # Original do DIO
```

---

## Exemplos de Requisições

### Criar Produto
```
desafio-API/
├── app/
│   ├── schemas/          # Schemas Pydantic (validação)
│   ├── usecases/         # Lógica de negócio
│   ├── controllers/      # Rotas FastAPI
│   ├── exceptions.py     # Exceções customizadas
│   ├── database.py       # Conexão MongoDB
│   ├── config.py         # Configurações
│   └── main.py           # App FastAPI
├── tests/
│   ├── test_quick.py     # Testes dos requisitos
```
# Produtos entre 5000 e 8000
curl "http://localhost:8000/products?price_min=5000&price_max=8000"
```

### Atualizar (PATCH)
```bash
curl -X PATCH "http://localhost:8000/products/{id}" \
  -H "Content-Type: application/json" \
  -d '{"price": 7000.00}'
```

### Deletar
```bash
curl -X DELETE "http://localhost:8000/products/{id}"
```

---

## Testes Disponíveis

| Teste | Arquivo | Status |
|-------|---------|--------|
| CREATE - Exceção | `test_quick.py` | |
| UPDATE - Not Found | `test_quick.py` | |
| UPDATE - updated_at | `test_quick.py` | |
| FILTRO - Preço | `test_quick.py` | |
| Schemas Pydantic | `test_schemas.py` | |
| Exceções | `test_exceptions.py` | |
| Usecases | `test_usecases.py` | |
| Controllers | `test_controllers.py` | |
| Integração | `test_integration.py` | |

---

## 🎓 Conceitos TDD Aplicados

- Tests First (escrever testes antes do código)
- Schemas (validação com Pydantic)
- Usecases (lógica de negócio isolada)
- Controllers (camada HTTP)
- Exceções (tratamento de erros)
- Testes Unitários
- Testes de Integração

---

## Documentação Adicional

- **DESAFIO.md** - Descrição completa dos 3 requisitos com code samples
- **IMPLEMENTATION.md** - Guia de implementação e exemplos de uso
- **docs/img/** - Diagramas da arquitetura (mermaid)

---

## Troubleshooting

### MongoDB não conecta
```bash
# Verifique se MongoDB está rodando
mongod

# Verifique .env
cat .env
```

### Testes falham
```bash
# Instale dependências novamente
poetry install

# Execute com verbose
poetry run pytest tests/ -v -s
```

### Porta 8000 em uso
```bash
poetry run uvicorn app.main:app --reload --port 8001
```

---

## Desafio Completo!

Todos os 3 requisitos foram implementados, testados e documentados.

**Próximas melhorias sugeridas:**
- Autenticação JWT
- Paginação aprimorada
- Logging
- Cache com Redis
- Docker/Docker Compose
- CI/CD com GitHub Actions

---

Desenvolvido com TDD
