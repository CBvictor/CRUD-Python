# 🐍 CRUD Python + SQL

CRUD completo em Python com SQLite — criação, leitura, atualização e remoção de usuários, com arquitetura em camadas pronta para produção.

## 📁 Estrutura do Projeto

```
crud_python/
├── database/
│   ├── __init__.py
│   └── connection.py       # Conexão com o banco de dados
├── models/
│   ├── __init__.py
│   └── user.py             # Modelo de dados (dataclass)
├── repositories/
│   ├── __init__.py
│   └── user_repository.py  # Acesso direto ao banco (SQL puro)
├── services/
│   ├── __init__.py
│   └── user_service.py     # Regras de negócio
├── utils/
│   ├── __init__.py
│   └── validators.py       # Validações reutilizáveis
├── main.py                 # Menu interativo no terminal
├── requirements.txt
└── README.md
```

## ⚙️ Requisitos

- Python 3.8+
- Sem dependências externas (usa `sqlite3` nativo)

## 🚀 Como rodar

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/crud_python.git
cd crud_python

# (Opcional) Crie um ambiente virtual
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows

# Instale as dependências (não há externas, mas boa prática)
pip install -r requirements.txt

# Execute
python main.py
```

## 🗄️ Banco de Dados

O projeto usa **SQLite** por padrão. O arquivo `app.db` é criado automaticamente na raiz do projeto.

Para usar outro banco (PostgreSQL, MySQL), basta adaptar o `database/connection.py`.

## 📋 Operações CRUD

| Operação | Método                        | Descrição                    |
|----------|-------------------------------|------------------------------|
| Create   | `create_user(name, email)`    | Cadastra um novo usuário     |
| Read     | `get_user(id)`                | Busca usuário por ID         |
| Read All | `list_users()`                | Lista todos os usuários      |
| Update   | `update_user(id, name, email)`| Atualiza dados do usuário    |
| Delete   | `delete_user(id)`             | Remove um usuário por ID     |

## 🏗️ Arquitetura

```
main.py  →  services/  →  repositories/  →  database/
             (regras)      (SQL puro)        (conexão)
```

- **Repository Pattern**: isola todo SQL nos repositórios
- **Service Layer**: contém validações e regras de negócio
- **Dataclasses**: modelos tipados e imutáveis

## 📝 Licença

MIT
