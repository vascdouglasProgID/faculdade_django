from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('cadastro/', views.cadastrar_usuario, name='cadastro'),

    path('disciplinas/', views.lista_disciplinas, name='lista_disciplinas'),
    path('disciplinas/nova/', views.criar_disciplina, name='criar_disciplina'),
    path('disciplinas/<int:pk>/', views.detalhe_disciplina, name='detalhe_disciplina'),
    path('disciplinas/<int:pk>/editar/', views.editar_disciplina, name='editar_disciplina'),
    path('disciplinas/<int:pk>/excluir/', views.excluir_disciplina, name='excluir_disciplina'),

    path('alunos/', views.lista_alunos, name='lista_alunos'),
    path('alunos/novo/', views.criar_aluno, name='criar_aluno'),
    path('alunos/<int:pk>/', views.detalhe_aluno, name='detalhe_aluno'),
    path('alunos/<int:pk>/editar/', views.editar_aluno, name='editar_aluno'),
    path('alunos/<int:pk>/excluir/', views.excluir_aluno, name='excluir_aluno'),

    path('matriculas/', views.lista_matriculas, name='lista_matriculas'),
    path('matriculas/nova/', views.criar_matricula, name='criar_matricula'),
    path('matriculas/<int:pk>/', views.detalhe_matricula, name='detalhe_matricula'),
    path('matriculas/<int:pk>/editar/', views.editar_matricula, name='editar_matricula'),
    path('matriculas/<int:pk>/excluir/', views.excluir_matricula, name='excluir_matricula'),
]
