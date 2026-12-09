# Diagrama ER — NES Acadêmico

```mermaid
erDiagram
    USER ||--o| ALUNO_ESTUDANTE_DO_NES : "OneToOneField (usuario)"
    ALUNO_ESTUDANTE_DO_NES ||--o{ MATRICULA : "ForeignKey (alunoEstudantedoNES)"
    DIISCIPLINA ||--o{ MATRICULA : "ForeignKey (diisciplina)"

    USER {
        int id PK
        string username
        string first_name
        string last_name
        string email
    }
    ALUNO_ESTUDANTE_DO_NES {
        int id PK
        int usuario_id FK
        string matricula UK
        string curso
    }
    DIISCIPLINA {
        int id PK
        string nome
        string codigo UK
        int carga_horaria_dele
        boolean ativa
    }
    MATRICULA {
        int id PK
        int alunoEstudantedoNES_id FK
        int diisciplina_id FK
        string status
        decimal nota_finalfinal
        date data_matricula
    }
```
