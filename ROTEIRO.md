# Site da Padaria — Roteiro (versão simples)

Entregas: link do GitHub + PDF com prints e explicação (o PDF eu monto).

Ideia: o cliente vê os produtos e faz uma encomenda para retirar,
assim não precisa pegar fila.

## Etapa 0 — Ambiente
- [ ] Terminal: `python --version`
- [ ] `python -m venv venv`
- [ ] `venv\Scripts\activate`
- [ ] `pip install django`

## Etapa 1 — Projeto
- [ ] `django-admin startproject config .`
- [ ] `python manage.py startapp loja`
- [ ] Colocar `'loja'` no INSTALLED_APPS
- [ ] `python manage.py runserver` e abrir http://127.0.0.1:8000

## Etapa 2 — Models (só dois)
- **Produto**: nome, preço, descrição
- **Pedido**: nome do cliente, telefone, produto, quantidade, horário de retirada
- [ ] `makemigrations` e `migrate`

## Etapa 3 — Admin
- [ ] Registrar Produto e Pedido no admin.py
- [ ] `createsuperuser` e cadastrar alguns produtos

## Etapa 4 — Páginas (três)
- Início
- Produtos (lista)
- Encomendar (formulário que salva o Pedido)

## Etapa 5 — GitHub
- [ ] `.gitignore` com venv e db.sqlite3
- [ ] Subir o código

## Etapa 6 — Relatório (comigo)
