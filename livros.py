from flask import Blueprint, request, jsonify
from database import get_db_connection
from routes.auth import admin_required

livros_bp = Blueprint("livros", __name__)


def _formatar_livro(row):
    return {
        "id": row["id"],
        "titulo": row["titulo"],
        "ano": row["ano"],
        "autor_id": row["autor_id"],
        "autor": {
            "id": row["autor_id"],
            "nome": row["autor_nome"],
            "nacionalidade": row["autor_nacionalidade"],
        },
    }


@livros_bp.route("/livros", methods=["GET"])
def listar_livros():
    conn = get_db_connection()
    livros = conn.execute("""
        SELECT
            l.id,
            l.titulo,
            l.ano,
            l.autor_id,
            a.nome AS autor_nome,
            a.nacionalidade AS autor_nacionalidade
        FROM livros l
        INNER JOIN autores a ON l.autor_id = a.id
        ORDER BY l.id
    """).fetchall()
    conn.close()

    return jsonify([_formatar_livro(livro) for livro in livros]), 200


@livros_bp.route("/livros/<int:livro_id>", methods=["GET"])
def consultar_livro(livro_id):
    conn = get_db_connection()
    livro = conn.execute("""
        SELECT
            l.id,
            l.titulo,
            l.ano,
            l.autor_id,
            a.nome AS autor_nome,
            a.nacionalidade AS autor_nacionalidade
        FROM livros l
        INNER JOIN autores a ON l.autor_id = a.id
        WHERE l.id = ?
    """, (livro_id,)).fetchone()
    conn.close()

    if not livro:
        return jsonify({"erro": "Livro não encontrado."}), 404

    return jsonify(_formatar_livro(livro)), 200


@livros_bp.route("/livros", methods=["POST"])
@admin_required
def cadastrar_livro():
    dados = request.get_json(silent=True)
    if not dados:
        return jsonify({"erro": "Corpo da requisição deve ser um JSON válido."}), 400

    titulo = dados.get("titulo", "").strip()
    ano = dados.get("ano")
    autor_id = dados.get("autor_id")

    if not titulo or autor_id is None:
        return jsonify({"erro": "Os campos 'titulo' e 'autor_id' são obrigatórios."}), 400

    if ano is not None and not isinstance(ano, int):
        return jsonify({"erro": "O campo 'ano' deve ser um número inteiro."}), 400

    conn = get_db_connection()
    autor = conn.execute(
        "SELECT id, nome, nacionalidade FROM autores WHERE id = ?",
        (autor_id,),
    ).fetchone()

    if not autor:
        conn.close()
        return jsonify({"erro": "Autor informado não existe."}), 404

    cursor = conn.execute(
        "INSERT INTO livros (titulo, ano, autor_id) VALUES (?, ?, ?)",
        (titulo, ano, autor_id),
    )
    conn.commit()
    livro_id = cursor.lastrowid
    conn.close()

    return jsonify({
        "mensagem": "Livro cadastrado com sucesso.",
        "livro": {
            "id": livro_id,
            "titulo": titulo,
            "ano": ano,
            "autor_id": autor_id,
            "autor": dict(autor),
        },
    }), 201


@livros_bp.route("/livros/<int:livro_id>", methods=["PUT"])
def atualizar_livro(livro_id):
    dados = request.get_json(silent=True)
    if not dados:
        return jsonify({"erro": "Corpo da requisição deve ser um JSON válido."}), 400

    titulo = dados.get("titulo", "").strip()
    ano = dados.get("ano")
    autor_id = dados.get("autor_id")

    if not titulo or autor_id is None:
        return jsonify({"erro": "Os campos 'titulo' e 'autor_id' são obrigatórios."}), 400

    if ano is not None and not isinstance(ano, int):
        return jsonify({"erro": "O campo 'ano' deve ser um número inteiro."}), 400

    conn = get_db_connection()
    livro_existente = conn.execute(
        "SELECT id FROM livros WHERE id = ?",
        (livro_id,),
    ).fetchone()

    if not livro_existente:
        conn.close()
        return jsonify({"erro": "Livro não encontrado."}), 404

    autor = conn.execute(
        "SELECT id, nome, nacionalidade FROM autores WHERE id = ?",
        (autor_id,),
    ).fetchone()

    if not autor:
        conn.close()
        return jsonify({"erro": "Autor informado não existe."}), 404

    conn.execute(
        "UPDATE livros SET titulo = ?, ano = ?, autor_id = ? WHERE id = ?",
        (titulo, ano, autor_id, livro_id),
    )
    conn.commit()
    conn.close()

    return jsonify({
        "mensagem": "Livro atualizado com sucesso.",
        "livro": {
            "id": livro_id,
            "titulo": titulo,
            "ano": ano,
            "autor_id": autor_id,
            "autor": dict(autor),
        },
    }), 200


@livros_bp.route("/livros/<int:livro_id>", methods=["DELETE"])
def excluir_livro(livro_id):
    conn = get_db_connection()
    livro_existente = conn.execute(
        "SELECT id FROM livros WHERE id = ?",
        (livro_id,),
    ).fetchone()

    if not livro_existente:
        conn.close()
        return jsonify({"erro": "Livro não encontrado."}), 404

    conn.execute("DELETE FROM livros WHERE id = ?", (livro_id,))
    conn.commit()
    conn.close()

    return jsonify({"mensagem": "Livro excluído com sucesso."}), 200


# Leonel Martins Linhares