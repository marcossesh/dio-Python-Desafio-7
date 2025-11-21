# Próximos Passos

Parabéns! Você completou o desafio TDD da Store API. Aqui estão as próximas ações:

## Checklist de Setup Local

- [ ] Clonar ou navegar até a pasta do projeto
- [ ] Instalar Poetry: `curl -sSL https://install.python-poetry.org | python3 -`
- [ ] Executar: `poetry install`
- [ ] Executar: `poetry shell`
- [ ] Copiar `.env.example` para `.env`
- [ ] Ter MongoDB instalado e rodando: `mongod`

## Validar Implementação

### Passo 1: Executar Testes Rápidos
```bash
poetry run pytest tests/test_quick.py -v
```

**Esperado**: 6 testes passando

### Passo 2: Executar Todos os Testes
```bash
poetry run pytest tests/ -v
```

**Esperado**: 33+ testes passando

### Passo 3: Verificar Cobertura de Testes
```bash
poetry run pytest --cov=app tests/
```

**Esperado**: Cobertura alta (>80%)

## Testar a API

### Passo 1: Iniciar Servidor
```bash
poetry run uvicorn app.main:app --reload
```

### Passo 2: Acessar Documentação Interativa
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Passo 3: Testar Endpoints

**Criar Produto:**
```bash
curl -X POST "http://localhost:8000/products" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Notebook",
    "description": "High performance",
    "price": 6500.00,
    "quantity": 5
  }'
```

**Listar com Filtro:**
```bash
curl "http://localhost:8000/products?price_min=5000&price_max=8000"
```

**Atualizar (PATCH):**
```bash
curl -X PATCH "http://localhost:8000/products/{product_id}" \
  -H "Content-Type: application/json" \
  -d '{"price": 7000.00}'
```

## Entender o Código

### Ordem Recomendada de Leitura

1. **START.md** - Quick start (5 min)
2. **DESAFIO.md** - Requisitos detalhados (10 min)
3. **ARCHITECTURE.md** - Diagramas de arquitetura (10 min)
4. **app/exceptions.py** - Exceções customizadas (5 min)
5. **app/schemas/__init__.py** - Schemas Pydantic (5 min)
6. **app/usecases/__init__.py** - Lógica de negócio (15 min)
7. **app/controllers/__init__.py** - Endpoints HTTP (10 min)
8. **tests/test_quick.py** - Testes dos requisitos (5 min)

**Total**: ~65 minutos para entender tudo

## Validar os 3 Requisitos

### Requisito 1: CREATE - Exceção de Inserção
- [ ] `app/exceptions.py` tem `InsertionError`
- [ ] `app/usecases/__init__.py` `create()` lança `InsertionError`
- [ ] `app/controllers/__init__.py` captura e retorna 500
- [ ] `tests/test_quick.py` testa com `test_req1_create_insertion_error()`

### Requisito 2: UPDATE (PATCH) - Not Found Exception
- [ ] `app/exceptions.py` tem `ProductNotFoundError`
- [ ] `app/usecases/__init__.py` `update()` lança `ProductNotFoundError`
- [ ] `app/controllers/__init__.py` captura e retorna 404
- [ ] `updated_at` atualiza automaticamente
- [ ] `updated_at` pode ser customizado
- [ ] `tests/test_quick.py` testa com `test_req2_update_not_found_error()`

### Requisito 3: FILTROS - Filtro de Preço
- [ ] `app/usecases/__init__.py` `list()` tem filtro de preço
- [ ] Query MongoDB com `$gt` e `$lt`
- [ ] `app/controllers/__init__.py` aceita `price_min` e `price_max`
- [ ] Filtro funciona (5000 < price < 8000)
- [ ] `tests/test_quick.py` testa com `test_req3_price_filter_query()`

## 🔧 Customizar/Estender o Projeto

### Adicionar Novo Endpoint

1. Criar teste em `tests/test_controllers.py`
2. Implementar lógica em `app/usecases/__init__.py`
3. Adicionar rota em `app/controllers/__init__.py`
4. Executar: `poetry run pytest`

### Exemplo: Endpoint de Busca por Nome

```python
# tests/test_controllers.py
def test_search_by_name():
    response = client.get("/products/search?name=Notebook")
    assert response.status_code == 200

# app/usecases/__init__.py
async def search(self, name: str) -> List[ProductSchema]:
    collection = mongo.db[self.collection_name]
    query = {"name": {"$regex": name, "$options": "i"}}
    cursor = collection.find(query)
    products = await cursor.to_list(length=None)
    return [ProductSchema(**product) for product in products]

# app/controllers/__init__.py
@router.get("/search")
async def search_products(name: str):
    return await product_usecase.search(name)
```

## Próximas Melhorias Sugeridas

### Curto Prazo (1-2 dias)
- [ ] Adicionar autenticação JWT
- [ ] Implementar paginação com cursor
- [ ] Adicionar logging
- [ ] Criar Docker/docker-compose
- [ ] GitHub Actions CI/CD

### Médio Prazo (1 semana)
- [ ] Cache com Redis
- [ ] Rate limiting
- [ ] Validação mais rigorosa
- [ ] Testes de performance
- [ ] Documentação OpenAPI

### Longo Prazo (2+ semanas)
- [ ] Dashboard admin
- [ ] Sistema de permissões (RBAC)
- [ ] Integração com sistemas externos
- [ ] Migração de dados
- [ ] Analytics

## 🐛 Troubleshooting

### MongoDB não conecta
```bash
# Verifique se está rodando
ps aux | grep mongod

# Inicie se necessário
mongod --dbpath ~/.mongodb/data
```

### Porta 8000 em uso
```bash
poetry run uvicorn app.main:app --reload --port 8001
```

### Testes falham
```bash
# Limpe cache
rm -rf .pytest_cache __pycache__

# Reinstale dependências
poetry install

# Execute com verbose
poetry run pytest tests/ -v -s
```

### Erro de importação
```bash
# Ative o ambiente
poetry shell

# Instale novamente
poetry install
```

## Documentação Adicional

- [FastAPI](https://fastapi.tiangolo.com/)
- [MongoDB](https://docs.mongodb.com/)
- [Motor](https://motor.readthedocs.io/)
- [Pydantic](https://docs.pydantic.dev/)
- [Pytest](https://docs.pytest.org/)
- [Poetry](https://python-poetry.org/)

## 🎓 Conceitos para Aprender

Agora que completou o desafio, considere estudar:

1. **Padrões de Design**
   - Repository Pattern
   - Dependency Injection
   - Factory Pattern

2. **Boas Práticas**
   - SOLID Principles
   - Clean Code
   - Design Patterns

3. **DevOps**
   - Docker
   - Kubernetes
   - CI/CD

4. **Testes Avançados**
   - Test Coverage
   - Mocking
   - Integration Tests

## 💡 Dicas Finais

1. **Estude o código**: Não apenas copie, entenda cada linha
2. **Faça modificações**: Tente adicionar novos recursos
3. **Pratique TDD**: Escreva testes antes do código
4. **Contribua**: Compartilhe seu código no GitHub
5. **Continue aprendendo**: FastAPI é apenas o começo

## Compartilhar seu Trabalho

### GitHub
```bash
git init
git add .
git commit -m "Store API - TDD com FastAPI + MongoDB"
git remote add origin https://github.com/seu-usuario/store-api
git push -u origin main
```

### Documentação
- Atualize o README.md com seus detalhes
- Adicione screenshots da API funcionando
- Documente suas escolhas técnicas

## 📞 Suporte

Qualquer dúvida ou problema:
1. Consulte a documentação dos frameworks
2. Procure por issues similares no GitHub
3. Participe de comunidades (Discord, Reddit)
4. Faça perguntas específicas no Stack Overflow

---

## Checklist Final

- [ ] Todos os 3 requisitos implementados
- [ ] Todos os testes passando
- [ ] Código documentado
- [ ] API testada localmente
- [ ] Documentação lida e compreendida
- [ ] Código compartilhado (opcional)
- [ ] Próximas melhorias identificadas

---

**Parabéns por completar o desafio!**

Agora você tem uma base sólida em TDD, FastAPI e MongoDB.

Continue praticando e aprendendo!

