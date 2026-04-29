# Achados e Perdidos — Condomínio Frankfurt

Aplicação web desenvolvida em **Python + Flask** para controle de itens de achados e perdidos do Condomínio Frankfurt.

Projeto acadêmico da disciplina **Projeto Integrador em Computação I (UNIVESP)**.

## Tecnologias utilizadas

- Python 3
- Flask
- Flask-SQLAlchemy
- SQLite (desenvolvimento local)
- Bootstrap 5 (CDN)
- Gunicorn (produção)

## Funcionalidades (CRUD completo)

- ✅ Cadastrar item
- ✅ Listar todos os itens
- ✅ Visualizar detalhes
- ✅ Editar item
- ✅ Excluir item com confirmação

## Estrutura do projeto

```text
/
├── app.py
├── models.py
├── requirements.txt
├── Procfile
├── .gitignore
├── README.md
├── /templates/
│   ├── base.html
│   ├── index.html
│   ├── novo.html
│   ├── detalhe.html
│   └── editar.html
└── /static/
    └── style.css
```

## Como executar localmente

1. Clone este repositório:
   ```bash
   git clone <URL_DO_SEU_REPOSITORIO>
   cd achados_perdidos_frankfurt
   ```

2. Crie e ative um ambiente virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure variáveis de ambiente (opcional para desenvolvimento):
   ```bash
   export SECRET_KEY="uma-chave-segura"
   ```

5. Execute a aplicação:
   ```bash
   python app.py
   ```

Acesse: `http://127.0.0.1:5000`

> O banco de dados é criado automaticamente na primeira execução com `db.create_all()`.

## Deploy no Render.com

1. Suba o projeto no GitHub.
2. No Render, crie um novo **Web Service** apontando para o repositório.
3. Configure:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
4. Defina variáveis de ambiente:
   - `SECRET_KEY`: chave segura
   - `DATABASE_URL` (opcional): se usar PostgreSQL no Render, informe a URL fornecida.

A aplicação já possui suporte a `DATABASE_URL` (incluindo ajuste de `postgres://` para `postgresql://`).

## Deploy no PythonAnywhere (alternativa)

- Configure um app Flask apontando para `app.py`.
- Instale as dependências do `requirements.txt`.
- Defina `SECRET_KEY` como variável de ambiente.

## Autor

Projeto desenvolvido para fins acadêmicos (UNIVESP).
