"""Aplicação Flask de Achados e Perdidos do Condomínio Frankfurt."""

import os
from datetime import datetime

from flask import Flask, flash, redirect, render_template, request, url_for

from models import Item, db


def create_app():
    """Fábrica da aplicação Flask."""
    app = Flask(__name__)

    # Chave secreta para sessões e mensagens flash.
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-key-altere-em-producao")

    # Configuração de banco com fallback para SQLite local.
    database_url = os.getenv("DATABASE_URL", "sqlite:///achados_perdidos.db")

    # Ajuste comum para deploy no Render (postgres:// -> postgresql://)
    if database_url.startswith("postgres://"):
        database_url = database_url.replace("postgres://", "postgresql://", 1)

    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    # Criação automática das tabelas na primeira execução.
    with app.app_context():
        db.create_all()

    @app.route("/")
    def index():
        """Página inicial com a listagem de todos os itens."""
        itens = Item.query.order_by(Item.data.desc(), Item.id.desc()).all()
        return render_template("index.html", itens=itens)

    @app.route("/itens/novo", methods=["GET", "POST"])
    def novo_item():
        """Cadastro de novo item encontrado."""
        if request.method == "POST":
            nome = request.form.get("nome", "").strip()
            descricao = request.form.get("descricao", "").strip()
            local = request.form.get("local", "").strip()
            data_str = request.form.get("data", "").strip()
            status = request.form.get("status", "Disponível").strip()

            if not nome or not descricao or not local or not data_str:
                flash("Preencha todos os campos obrigatórios.", "warning")
                return render_template("novo.html")

            if status not in ["Disponível", "Devolvido"]:
                flash("Status inválido. Escolha uma opção válida.", "danger")
                return render_template("novo.html")

            try:
                data_item = datetime.strptime(data_str, "%Y-%m-%d").date()
            except ValueError:
                flash("Data inválida. Utilize o formato correto.", "danger")
                return render_template("novo.html")

            item = Item(
                nome=nome,
                descricao=descricao,
                local=local,
                data=data_item,
                status=status,
            )
            db.session.add(item)
            db.session.commit()

            flash("Item cadastrado com sucesso!", "success")
            return redirect(url_for("index"))

        return render_template("novo.html")

    @app.route("/itens/<int:item_id>")
    def detalhe_item(item_id):
        """Exibe os detalhes de um item específico."""
        item = Item.query.get_or_404(item_id)
        return render_template("detalhe.html", item=item)

    @app.route("/itens/<int:item_id>/editar", methods=["GET", "POST"])
    def editar_item(item_id):
        """Atualiza os dados de um item existente."""
        item = Item.query.get_or_404(item_id)

        if request.method == "POST":
            nome = request.form.get("nome", "").strip()
            descricao = request.form.get("descricao", "").strip()
            local = request.form.get("local", "").strip()
            data_str = request.form.get("data", "").strip()
            status = request.form.get("status", "Disponível").strip()

            if not nome or not descricao or not local or not data_str:
                flash("Preencha todos os campos obrigatórios.", "warning")
                return render_template("editar.html", item=item)

            if status not in ["Disponível", "Devolvido"]:
                flash("Status inválido. Escolha uma opção válida.", "danger")
                return render_template("editar.html", item=item)

            try:
                data_item = datetime.strptime(data_str, "%Y-%m-%d").date()
            except ValueError:
                flash("Data inválida. Utilize o formato correto.", "danger")
                return render_template("editar.html", item=item)

            item.nome = nome
            item.descricao = descricao
            item.local = local
            item.data = data_item
            item.status = status

            db.session.commit()
            flash("Item atualizado com sucesso!", "success")
            return redirect(url_for("detalhe_item", item_id=item.id))

        return render_template("editar.html", item=item)

    @app.route("/itens/<int:item_id>/excluir", methods=["POST"])
    def excluir_item(item_id):
        """Remove um item da base de dados."""
        item = Item.query.get_or_404(item_id)
        db.session.delete(item)
        db.session.commit()

        flash("Item excluído com sucesso.", "success")
        return redirect(url_for("index"))

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
