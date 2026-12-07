# Biblioteca API (Flask + SQLite + JWT)

API REST modularizada desenvolvida em **Python** com **Flask**, **SQLite** e autenticação **JWT (Flask-JWT-Extended)** para gerenciamento de autores, livros e usuários com controle de acesso por perfil.

---

## Tecnologias Utilizadas

- **Python 3**
- **Flask 3.0.3**
- **Flask-JWT-Extended 4.6.0**
- **Werkzeug 3.0.3** (hash seguro de senhas)
- **SQLite3** (banco de dados relacional com integridade referencial ativada via `PRAGMA foreign_keys = ON`)

---

## Estrutura do Projeto

```text
biblioteca_api/
├── app.py              # Ponto de entrada, configuração do Flask/JWT e handlers de erro
├── database.py         # Conexão com SQLite e criação automática das tabelas
├── biblioteca.db       # Banco de dados SQLite (gerado automaticamente ao iniciar)
├── requirements.txt    # Dependências do projeto
├── README.md           # Documentação do projeto
└── routes/
    ├── __init__.py     # Exportação dos Blueprints
    ├── auth.py         # Rotas de cadastro, login, perfil e decorador @admin_required
    ├── autores.py      # CRUD de autores
    └── livros.py       # CRUD de livros com INNER JOIN de autores
