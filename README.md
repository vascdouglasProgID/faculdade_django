# Sistema Acadêmico NES (Django)

Aplicação web desenvolvida em Django com arquitetura MTV, ORM e Bootstrap para gerenciamento de disciplinas (`Diisciplina`), estudantes (`alunoEstudantedoNES`) e matrículas (`Matricula`).

## Funcionalidades
- CRUD completo (listar, detalhar, criar, editar e excluir) para Disciplinas, Alunos e Matrículas.
- Busca e filtros com Django ORM (`filter`, `exclude`, `select_related`, `Q`).
- Autenticação de usuários (cadastro, login e logout) e proteção de rotas de escrita com `@login_required`.
- Validações customizadas no modelo e nos formulários.

## Como rodar localmente
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 manage.py migrate
python3 manage.py runserver 0.0.0.0:8000
```
