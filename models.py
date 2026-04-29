"""Modelos de dados da aplicação Achados e Perdidos."""

from flask_sqlalchemy import SQLAlchemy

# Instância global do SQLAlchemy para ser inicializada no app.py
db = SQLAlchemy()


class Item(db.Model):
    """Representa um item cadastrado no sistema de achados e perdidos."""

    __tablename__ = "item"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nome = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.Text, nullable=False)
    local = db.Column(db.String(150), nullable=False)
    data = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(20), nullable=False, default="Disponível")

    def __repr__(self):
        return f"<Item id={self.id} nome='{self.nome}' status='{self.status}'>"
