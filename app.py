import os
from datetime import timedelta
from flask import Flask, jsonify
from flask_jwt_extended import JWTManager
from database import init_db
from routes import autores_bp, livros_bp, auth_bp


def create_app():
    app = Flask(__name__)

    app.config["JWT_SECRET_KEY"] = os.environ.get(
        "JWT_SECRET_KEY", "chave-secreta-biblioteca-api-2026"
    )
    app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=2)

    jwt = JWTManager(app)

    # Inicializa o banco SQLite
    init_db()

    # Registro dos Blueprints
    app.register_blueprint(autores_bp)
    app.register_blueprint(livros_bp)
    app.register_blueprint(auth_bp)

    # Tratamento padronizado de erros JWT
    @jwt.unauthorized_loader
    def token_ausente_callback(motivo):
        return jsonify({"erro": "Token de autenticação ausente ou inválido.", "detalhe": motivo}), 401

    @jwt.invalid_token_loader
    def token_invalido_callback(motivo):
        return jsonify({"erro": "Token JWT inválido.", "detalhe": motivo}), 401

    @jwt.expired_token_loader
    def token_expirado_callback(jwt_header, jwt_payload):
        return jsonify({"erro": "Token JWT expirado. Faça login novamente."}), 401

    # Tratamento padronizado de erros HTTP
    @app.errorhandler(400)
    def bad_request(error):
        return jsonify({"erro": "Requisição inválida."}), 400

    @app.errorhandler(404)
    def not_found(error):
        return jsonify({"erro": "Recurso ou rota não encontrada."}), 404

    @app.errorhandler(405)
    def method_not_allowed(error):
        return jsonify({"erro": "Método HTTP não permitido para esta rota."}), 405

    @app.errorhandler(500)
    def internal_server_error(error):
        return jsonify({"erro": "Erro interno no servidor."}), 500

    @app.route("/", methods=["GET"])
    def index():
        return jsonify({
            "mensagem": "API REST da Biblioteca em funcionamento.",
            "modulos": ["/autores", "/livros", "/cadastro", "/login", "/perfil"],
        }), 200

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)

# Leonel Martins Linhares