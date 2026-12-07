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
Instalação e Execução1. Clone o repositório e acesse a pastaBashgit clone <url-do-repositorio>
cd biblioteca_api
2. Crie e ative um ambiente virtualLinux / macOS:Bashpython3 -m venv venv
source venv/bin/activate
Windows:Bashpython -m venv venv
venv\Scripts\activate
3. Instale as dependênciasBashpip install -r requirements.txt
4. Configure a chave secreta do JWT (opcional)Por padrão, a aplicação usa uma chave interna para desenvolvimento. Para definir uma chave própria via variável de ambiente:Linux / macOS:Bashexport JWT_SECRET_KEY="sua-chave-super-secreta"
Windows (PowerShell):PowerShell$env:JWT_SECRET_KEY="sua-chave-super-secreta"
5. Execute a aplicaçãoBashpython app.py
O banco de dados biblioteca.db será criado automaticamente na primeira execução. A API estará disponível em:Plaintext[http://127.0.0.1:5000](http://127.0.0.1:5000)
Modelo de DadosO banco SQLite cria automaticamente três tabelas:autores: id, nome (obrigatório), nacionalidade (opcional).livros: id, titulo (obrigatório), ano (opcional, inteiro), autor_id (FK para autores.id com ON DELETE RESTRICT).usuarios: id, nome, email (único), senha (armazenada com hash), perfil (usuario ou administrador, padrão usuario).Documentação dos EndpointsStatus da APIMétodoRotaAutenticaçãoDescriçãoGET/PúblicaVerifica se a API está ativa e lista os módulos disponíveis.Autenticação e UsuáriosMétodoRotaAutenticaçãoDescriçãoPOST/cadastroPúblicaCadastra um novo usuário (usuario ou administrador).POST/loginPúblicaAutentica o usuário e retorna um access_token JWT (válido por 2 horas).GET/perfilJWT (Bearer)Retorna os dados do usuário autenticado.AutoresMétodoRotaAutenticaçãoDescriçãoGET/autoresPúblicaLista todos os autores cadastrados.GET/autores/<id>PúblicaConsulta um autor específico pelo ID.POST/autoresPúblicaCadastra um novo autor.PUT/autores/<id>PúblicaAtualiza os dados de um autor existente.DELETE/autores/<id>PúblicaExclui um autor (retorna 409 se houver livros vinculados).LivrosMétodoRotaAutenticaçãoDescriçãoGET/livrosPúblicaLista todos os livros com os dados completos do autor (INNER JOIN).GET/livros/<id>PúblicaConsulta um livro específico pelo ID com os dados do autor.POST/livrosJWT + AdminCadastra um novo livro (requer perfil administrador).PUT/livros/<id>PúblicaAtualiza um livro existente (valida se o livro e o autor existem).DELETE/livros/<id>PúblicaExclui um livro pelo ID.Exemplos de Uso (curl)1. Cadastrar um administradorBashcurl -X POST [http://127.0.0.1:5000/cadastro](http://127.0.0.1:5000/cadastro) \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Admin Biblioteca",
    "email": "admin@biblioteca.com",
    "senha": "123456",
    "perfil": "administrador"
  }'
2. Fazer login e obter o Token JWTBashcurl -X POST [http://127.0.0.1:5000/login](http://127.0.0.1:5000/login) \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@biblioteca.com",
    "senha": "123456"
  }'
3. Consultar perfil autenticadoBashcurl -X GET [http://127.0.0.1:5000/perfil](http://127.0.0.1:5000/perfil) \
  -H "Authorization: Bearer <SEU_ACCESS_TOKEN>"
4. Cadastrar um autorBashcurl -X POST [http://127.0.0.1:5000/autores](http://127.0.0.1:5000/autores) \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Machado de Assis",
    "nacionalidade": "Brasileira"
  }'
5. Cadastrar um livro (requer token de administrador)Bashcurl -X POST [http://127.0.0.1:5000/livros](http://127.0.0.1:5000/livros) \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <SEU_ACCESS_TOKEN>" \
  -d '{
    "titulo": "Dom Casmurro",
    "ano": 1899,
    "autor_id": 1
  }'
Códigos de Resposta HTTP200 OK: Consulta, login, atualização ou exclusão realizada com sucesso.201 Created: Recurso (usuário, autor ou livro) criado com sucesso.400 Bad Request: JSON inválido ou campos obrigatórios ausentes/incorretos.401 Unauthorized: Credenciais inválidas ou token JWT ausente, inválido ou expirado.403 Forbidden: Usuário autenticado sem permissão de administrador para a rota.404 Not Found: Recurso ou rota não encontrada.405 Method Not Allowed: Método HTTP não suportado na rota.409 Conflict: E-mail já cadastrado ou tentativa de excluir autor com livros vinculados.500 Internal Server Error: Erro interno inesperado no servidor.AutorLeonel Martins Linhares
