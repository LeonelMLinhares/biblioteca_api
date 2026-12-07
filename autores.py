import sqlite3
from flask import Blueprint, request, jsonify
from database import get_db_connection

autores_bp = Blueprint("autores", __name__)


@autores_bp.route("/autores", methods=["GET"])
def listar_autores():
    conn = get_db_connection()
    autores = conn.execute("SELECT id, nome, nacionalidade FROM autores ORDER BY id").fetchall()
    conn.close()

    return jsonify([dict(autor) for autor in autores]), 200


@autores_bp.route("/autores/<int:autor_id>", methods=["GET"])
def consultar_autor(autor_id):
    conn = get_db_connection()
    autor = conn.execute(
        "SELECT id, nome, nacionalidade FROM autores WHERE id = ?",
        (autor_id,),
    ).fetchone()
    conn.close()

    if not autor:
        return jsonify({"erro": "Autor não encontrado."}), 404

    return jsonify(dict(autor)), 200


@autores_bp.route("/autores", methods=["POST"])
def cadastrar_autor():
    dados = request.get_json(silent=True)
    if not dados:
        return jsonify({"erro": "Corpo da requisição deve ser um JSON válido."}), 400

    nome = dados.get("nome", "").strip()
    nacionalidade = dados.get("nacionalidade")
    if isinstance(nacionalidade, str):
        nacionalidade = nacionalidade.strip() or None

    if not nome:
        return jsonify({"erro": "O campo 'nome' é obrigatório."}), 400

    conn = get_db_connection()
    cursor = conn.execute(
        "INSERT INTO autores (nome, nacionalidade) VALUES (?, ?)",
        (nome, nacionalidade),
    )
    conn.commit()
    autor_id = cursor.lastrowid
    conn.close()

    return jsonify({
        "mensagem": "Autor cadastrado com sucesso.",
        "autor": {
            "id": autor_id,
            "nome": nome,
            "nacionalidade": nacionalidade,
        },
    }), 201


@autores_bp.route("/autores/<int:autor_id>", methods=["PUT"])
def atualizar_autor(autor_id):
    dados = request.get_json(silent=True)
    if not dados:
        return jsonify({"erro": "Corpo da requisição deve ser um JSON válido."}), 400

    nome = dados.get("nome", "").strip()
    nacionalidade = dados.get("nacionalidade")
    if isinstance(nacionalidade, str):
        nacionalidade = nacionalidade.strip() or None

    if not nome:
        return jsonify({"erro": "O campo 'nome' é obrigatório."}), 400

    conn = get_db_connection()
    autor_existente = conn.execute(
        "SELECT id FROM autores WHERE id = ?",
        (autor_id,),
    ).fetchone()

    if not autor_existente:
        conn.close()
        return jsonify({"erro": "Autor não encontrado."}), 404

    conn.execute(
        "UPDATE autores SET nome = ?, nacionalidade = ? WHERE id = ?",
        (nome, nacionalidade, autor_id),
    )
    conn.commit()
    conn.close()

    return jsonify({
        "mensagem": "Autor atualizado com sucesso.",
        "autor": {
            "id": autor_id,
            "nome": nome,
            "nacionalidade": nacionalidade,
        },
    }), 200


@autores_bp.route("/autores/<int:autor_id>", methods=["DELETE"])
def excluir_autor(autor_id):
    conn = get_db_connection()
    autor_existente = conn.execute(
        "SELECT id FROM autores WHERE id = ?",
        (autor_id,),
    ).fetchone()

    if not autor_existente:
        conn.close()
        return jsonify({"erro": "Autor não encontrado."}), 404

    try:
        conn.execute("DELETE FROM autores WHERE id = ?", (autor_id,))
        conn.commit()
    except sqlite3.IntegrityError:
        conn.close()
        return jsonify({
            "erro": "Não é possível excluir o autor pois existem livros vinculados a ele."
        }), 409

    conn.close()
    return jsonify({"mensagem": "Autor excluído com sucesso."}), 200


# Leonel Martins Linhares