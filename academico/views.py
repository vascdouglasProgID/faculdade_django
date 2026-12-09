from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AlunoForm, CadastroUsuarioForm, DiisciplinaForm, MatriculaForm
from .models import Diisciplina, Matricula, alunoEstudantedoNES


def home(request):
    total_disciplinas = Diisciplina.objects.filter(ativa=True).count()
    total_alunos = alunoEstudantedoNES.objects.select_related('usuario').count()
    matriculas_ativas = (
        Matricula.objects.select_related('alunoEstudantedoNES__usuario', 'diisciplina')
        .exclude(status='TRANCADO')
    )
    contexto = {
        'total_disciplinas': total_disciplinas,
        'total_alunos': total_alunos,
        'total_matriculas_ativas': matriculas_ativas.count(),
        'ultimas_matriculas': matriculas_ativas.order_by('-id')[:5],
    }
    return render(request, 'academico/home.html', contexto)


def cadastrar_usuario(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = CadastroUsuarioForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            messages.success(request, 'Conta criada com sucesso! Você já está conectado.')
            return redirect('home')
        messages.error(request, 'Revise os campos do formulário de cadastro.')
    else:
        form = CadastroUsuarioForm()
    return render(request, 'registration/cadastro.html', {'form': form})


def lista_disciplinas(request):
    busca = request.GET.get('q', '').strip()
    apenas_ativas = request.GET.get('ativas', '')

    disciplinas = Diisciplina.objects.all().order_by('codigo')
    if busca:
        disciplinas = disciplinas.filter(Q(nome__icontains=busca) | Q(codigo__icontains=busca))
    if apenas_ativas == '1':
        disciplinas = disciplinas.filter(ativa=True)

    return render(
        request,
        'academico/disciplina_lista.html',
        {'disciplinas': disciplinas, 'busca': busca, 'apenas_ativas': apenas_ativas},
    )


def detalhe_disciplina(request, pk):
    disciplina = get_object_or_404(Diisciplina, pk=pk)
    matriculas = disciplina.matriculas.select_related('alunoEstudantedoNES__usuario').all()
    return render(
        request,
        'academico/disciplina_detalhe.html',
        {'disciplina': disciplina, 'matriculas': matriculas},
    )


@login_required
def criar_disciplina(request):
    if request.method == 'POST':
        form = DiisciplinaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Disciplina cadastrada com sucesso.')
            return redirect('lista_disciplinas')
        messages.error(request, 'Não foi possível salvar. Verifique os dados informados.')
    else:
        form = DiisciplinaForm()
    return render(request, 'academico/form_generico.html', {'form': form, 'titulo': 'Nova Disciplina'})


@login_required
def editar_disciplina(request, pk):
    disciplina = get_object_or_404(Diisciplina, pk=pk)
    if request.method == 'POST':
        form = DiisciplinaForm(request.POST, instance=disciplina)
        if form.is_valid():
            form.save()
            messages.success(request, 'Disciplina atualizada com sucesso.')
            return redirect('detalhe_disciplina', pk=disciplina.pk)
        messages.error(request, 'Verifique os campos antes de salvar.')
    else:
        form = DiisciplinaForm(instance=disciplina)
    return render(request, 'academico/form_generico.html', {'form': form, 'titulo': 'Editar Disciplina'})


@login_required
def excluir_disciplina(request, pk):
    disciplina = get_object_or_404(Diisciplina, pk=pk)
    if request.method == 'POST':
        disciplina.delete()
        messages.success(request, 'Disciplina excluída com sucesso.')
        return redirect('lista_disciplinas')
    return render(
        request,
        'academico/confirmar_exclusao.html',
        {'objeto': disciplina, 'cancelar_url': 'lista_disciplinas'},
    )


def lista_alunos(request):
    busca = request.GET.get('q', '').strip()
    alunos = alunoEstudantedoNES.objects.select_related('usuario').order_by('matricula')
    if busca:
        alunos = alunos.filter(
            Q(matricula__icontains=busca)
            | Q(curso__icontains=busca)
            | Q(usuario__username__icontains=busca)
            | Q(usuario__first_name__icontains=busca)
            | Q(usuario__last_name__icontains=busca)
        )
    return render(request, 'academico/aluno_lista.html', {'alunos': alunos, 'busca': busca})


def detalhe_aluno(request, pk):
    aluno = get_object_or_404(alunoEstudantedoNES.objects.select_related('usuario'), pk=pk)
    matriculas = aluno.matriculas.select_related('diisciplina').all()
    return render(request, 'academico/aluno_detalhe.html', {'aluno': aluno, 'matriculas': matriculas})


@login_required
def criar_aluno(request):
    if request.method == 'POST':
        form = AlunoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Aluno cadastrado com sucesso.')
            return redirect('lista_alunos')
        messages.error(request, 'Confira os campos obrigatórios do aluno.')
    else:
        form = AlunoForm()
    return render(request, 'academico/form_generico.html', {'form': form, 'titulo': 'Novo Aluno'})


@login_required
def editar_aluno(request, pk):
    aluno = get_object_or_404(alunoEstudantedoNES, pk=pk)
    if request.method == 'POST':
        form = AlunoForm(request.POST, instance=aluno)
        if form.is_valid():
            form.save()
            messages.success(request, 'Dados do aluno atualizados.')
            return redirect('detalhe_aluno', pk=aluno.pk)
        messages.error(request, 'Verifique os dados do aluno.')
    else:
        form = AlunoForm(instance=aluno)
    return render(request, 'academico/form_generico.html', {'form': form, 'titulo': 'Editar Aluno'})


@login_required
def excluir_aluno(request, pk):
    aluno = get_object_or_404(alunoEstudantedoNES, pk=pk)
    if request.method == 'POST':
        aluno.delete()
        messages.success(request, 'Aluno removido com sucesso.')
        return redirect('lista_alunos')
    return render(
        request,
        'academico/confirmar_exclusao.html',
        {'objeto': aluno, 'cancelar_url': 'lista_alunos'},
    )


def lista_matriculas(request):
    busca = request.GET.get('q', '').strip()
    status_filtro = request.GET.get('status', '').strip()

    matriculas = Matricula.objects.select_related('alunoEstudantedoNES__usuario', 'diisciplina').order_by('-id')
    if busca:
        matriculas = matriculas.filter(
            Q(alunoEstudantedoNES__matricula__icontains=busca)
            | Q(alunoEstudantedoNES__usuario__username__icontains=busca)
            | Q(diisciplina__codigo__icontains=busca)
            | Q(diisciplina__nome__icontains=busca)
        )
    if status_filtro:
        matriculas = matriculas.filter(status=status_filtro)

    return render(
        request,
        'academico/matricula_lista.html',
        {
            'matriculas': matriculas,
            'busca': busca,
            'status_filtro': status_filtro,
            'status_choices': Matricula.STATUS_CHOICES,
        },
    )


def detalhe_matricula(request, pk):
    matricula = get_object_or_404(
        Matricula.objects.select_related('alunoEstudantedoNES__usuario', 'diisciplina'),
        pk=pk,
    )
    return render(request, 'academico/matricula_detalhe.html', {'matricula': matricula})


@login_required
def criar_matricula(request):
    if request.method == 'POST':
        form = MatriculaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Matrícula registrada com sucesso.')
            return redirect('lista_matriculas')
        messages.error(request, 'Não foi possível salvar a matrícula. Verifique duplicidade ou nota.')
    else:
        form = MatriculaForm()
    return render(request, 'academico/form_generico.html', {'form': form, 'titulo': 'Nova Matrícula'})


@login_required
def editar_matricula(request, pk):
    matricula = get_object_or_404(Matricula, pk=pk)
    if request.method == 'POST':
        form = MatriculaForm(request.POST, instance=matricula)
        if form.is_valid():
            form.save()
            messages.success(request, 'Matrícula atualizada com sucesso.')
            return redirect('detalhe_matricula', pk=matricula.pk)
        messages.error(request, 'Verifique os campos da matrícula.')
    else:
        form = MatriculaForm(instance=matricula)
    return render(request, 'academico/form_generico.html', {'form': form, 'titulo': 'Editar Matrícula'})


@login_required
def excluir_matricula(request, pk):
    matricula = get_object_or_404(Matricula, pk=pk)
    if request.method == 'POST':
        matricula.delete()
        messages.success(request, 'Matrícula excluída com sucesso.')
        return redirect('lista_matriculas')
    return render(
        request,
        'academico/confirmar_exclusao.html',
        {'objeto': matricula, 'cancelar_url': 'lista_matriculas'},
    )
