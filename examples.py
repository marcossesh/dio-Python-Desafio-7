"""
Este arquivo demonstra como usar a API através de exemplos Python
Execute com: poetry run python examples.py
"""

import asyncio
from datetime import datetime
from app.schemas import ProductSchema, ProductUpdateSchema
from app.exceptions import ProductNotFoundError, InsertionError


async def main():
    print("=" * 70)
    print("EXEMPLOS DE USO - Store API")
    print("=" * 70)
    print()

    # Exemplo 1: Criar Product Schema
    print("Criar Product Schema")
    print("-" * 70)
    product = ProductSchema(
        name="Notebook Dell XPS 15",
        description="Laptop de alto desempenho para desenvolvimento",
        price=6500.00,
        quantity=5
    )
    print(f"   Nome: {product.name}")
    print(f"   Preço: R$ {product.price:.2f}")
    print(f"   Quantidade: {product.quantity}")
    print(f"   Criado em: {product.created_at}")
    print()

    # Exemplo 2: Atualizar Product
    print("Atualizar Product (PATCH)")
    print("-" * 70)
    update = ProductUpdateSchema(
        price=7000.00,
        quantity=3
    )
    print(f"   Novo preço: R$ {update.price:.2f}")
    print(f"   Nova quantidade: {update.quantity}")
    print()

    # Exemplo 3: Customizar updated_at
    print("Customizar updated_at")
    print("-" * 70)
    custom_date = datetime(2024, 11, 20, 15, 30, 0)
    update_custom = ProductUpdateSchema(
        price=7500.00,
        updated_at=custom_date
    )
    print(f"   Novo preço: R$ {update_custom.price:.2f}")
    print(f"   Data customizada: {update_custom.updated_at}")
    print()

    # Exemplo 4: Filtro de Preço
    print("Filtro de Preço (5000 < price < 8000)")
    print("-" * 70)
    products = [
        {"name": "Mouse", "price": 50.00},
        {"name": "Teclado", "price": 200.00},
        {"name": "Monitor", "price": 1500.00},
        {"name": "Notebook", "price": 6500.00},
        {"name": "Monitor Premium", "price": 7000.00},
        {"name": "Servidor", "price": 15000.00},
    ]

    price_min = 5000.00
    price_max = 8000.00
    
    filtered = [
        p for p in products
        if price_min < p["price"] < price_max
    ]
    
    print(f"   Total de produtos: {len(products)}")
    print(f"   Filtro: {price_min} < preço < {price_max}")
    print(f"   Produtos encontrados: {len(filtered)}")
    for p in filtered:
        print(f"     - {p['name']}: R$ {p['price']:.2f}")
    print()

    # Exemplo 5: Exceções
    print("Tratamento de Exceções")
    print("-" * 70)
    
    # InsertionError
    try:
        raise InsertionError("Falha ao conectar ao banco de dados")
    except InsertionError as e:
        print(f"   InsertionError: {e.message}")
    
    # ProductNotFoundError
    try:
        raise ProductNotFoundError("607f1f77bcf86cd799439011")
    except ProductNotFoundError as e:
        print(f"   ProductNotFoundError: {e.message}")
    print()

    # Resumo Final
    print("=" * 70)
    print("RESUMO DOS REQUISITOS")
    print("=" * 70)
    print()
    """
    Este arquivo demonstra como usar a API através de exemplos Python
    Execute com: poetry run python examples.py
    """

    import asyncio
    from datetime import datetime
    from app.schemas import ProductSchema, ProductUpdateSchema
    from app.exceptions import ProductNotFoundError, InsertionError


    async def main():
        print("=" * 70)
        print("EXEMPLOS DE USO - Store API")
        print("=" * 70)
        print()

        # Exemplo 1: Criar Product Schema
        print("Criar Product Schema")
        print("-" * 70)
        product = ProductSchema(
            name="Notebook Dell XPS 15",
            description="Laptop de alto desempenho para desenvolvimento",
            price=6500.00,
            quantity=5
        )
        print(f"   Nome: {product.name}")
        print(f"   Preço: R$ {product.price:.2f}")
        print(f"   Quantidade: {product.quantity}")
        print(f"   Criado em: {product.created_at}")
        print()

        # Exemplo 2: Atualizar Product
        print("Atualizar Product (PATCH)")
        print("-" * 70)
        update = ProductUpdateSchema(
            price=7000.00,
            quantity=3
        )
        print(f"   Novo preço: R$ {update.price:.2f}")
        print(f"   Nova quantidade: {update.quantity}")
        print()

        # Exemplo 3: Customizar updated_at
        print("Customizar updated_at")
        print("-" * 70)
        custom_date = datetime(2024, 11, 20, 15, 30, 0)
        update_custom = ProductUpdateSchema(
            price=7500.00,
            updated_at=custom_date
        )
        print(f"   Novo preço: R$ {update_custom.price:.2f}")
        print(f"   Data customizada: {update_custom.updated_at}")
        print()

        # Exemplo 4: Filtro de Preço
        print("Filtro de Preço (5000 < price < 8000)")
        print("-" * 70)
        products = [
            {"name": "Mouse", "price": 50.00},
            {"name": "Teclado", "price": 200.00},
            {"name": "Monitor", "price": 1500.00},
            {"name": "Notebook", "price": 6500.00},
            {"name": "Monitor Premium", "price": 7000.00},
            {"name": "Servidor", "price": 15000.00},
        ]

        price_min = 5000.00
        price_max = 8000.00
    
        filtered = [
            p for p in products
            if price_min < p["price"] < price_max
        ]
    
        print(f"   Total de produtos: {len(products)}")
        print(f"   Filtro: {price_min} < preço < {price_max}")
        print(f"   Produtos encontrados: {len(filtered)}")
        for p in filtered:
            print(f"     - {p['name']}: R$ {p['price']:.2f}")
        print()

        # Exemplo 5: Exceções
        print("Tratamento de Exceções")
        print("-" * 70)
    
        # InsertionError
        try:
            raise InsertionError("Falha ao conectar ao banco de dados")
        except InsertionError as e:
            print(f"   InsertionError: {e.message}")
    
        # ProductNotFoundError
        try:
            raise ProductNotFoundError("607f1f77bcf86cd799439011")
        except ProductNotFoundError as e:
            print(f"   ProductNotFoundError: {e.message}")
        print()

        # Resumo Final
        print("=" * 70)
        print("RESUMO DOS REQUISITOS")
        print("=" * 70)
        print()
        print("Requisito 1: CREATE - Exceção de Inserção")
        print("   - InsertionError capturada na controller")
        print("   - Retorna status 500 com mensagem amigável")
        print("")
        print("Requisito 2: UPDATE (PATCH) - Not Found Exception")
        print("   - ProductNotFoundError capturada na controller")
        print("   - Retorna status 404 quando não encontrado")
        print("   - updated_at atualiza automaticamente")
        print("   - updated_at pode ser customizado")
        print("")
        print("Requisito 3: FILTROS - Filtro de Preço")
        print("   - Filtro (5000 < price < 8000)")
        print("   - Parâmetros price_min e price_max")
        print("   - Query MongoDB com $gt e $lt")
        print("")
        print("=" * 70)
        print("ENDPOINTS DISPONÍVEIS")
        print("=" * 70)
        print()
        print("POST   /products                    # Criar produto")
        print("GET    /products                    # Listar produtos")
        print("GET    /products?price_min=X&price_max=Y  # Com filtro")
        print("GET    /products/{id}               # Obter produto")
        print("PUT    /products/{id}               # Atualizar (PUT)")
        print("PATCH  /products/{id}               # Atualizar (PATCH)")
        print("DELETE /products/{id}               # Deletar produto")
        print()


    if __name__ == "__main__":
        asyncio.run(main())
