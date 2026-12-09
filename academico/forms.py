from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Diisciplina, alunoEstudantedoNES, Matricula


class BootstrapFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            widget = campo.widget
            if isinstance(widget, forms.CheckboxInput):
                widget.attrs['class'] = 'form-check-input'
            elif isinstance(widget, forms.Select):
                widget.attrs['class'] = 'form-select'
            else:
                atual = widget.attrs.get('class', '')
                widget.attrs['class'] = f'{atual} form-control'.strip()


class CadastroUsuarioForm(BootstrapFormMixin, UserCreationForm):
    first_name = forms.CharField(label='Nome', max_length=100, required=True)
    last_name = forms.CharField(label='Sobrenome', max_length=100, required=True)
    email = forms.EmailField(label='E-mail', required=True)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']


class DiisciplinaForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Diisciplina
        fields = ['nome', 'codigo', 'carga_horaria_dele', 'ativa']
        labels = {
            'nome': 'Nome da disciplina',
            'codigo': 'Código',
            'carga_horaria_dele': 'Carga horária',
            'ativa': 'Disciplina ativa',
        }

    def clean_carga_horaria_dele(self):
        ch = self.cleaned_data.get('carga_horaria_dele')
        if ch is not None and ch <= 0:
            raise forms.ValidationError('A carga horária precisa ser maior que zero.')
        return ch


class AlunoForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = alunoEstudantedoNES
        fields = ['usuario', 'matricula', 'curso']
        labels = {
            'usuario': 'Usuário do sistema',
            'matricula': 'Número de matrícula',
            'curso': 'Curso',
        }


class MatriculaForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Matricula
        fields = ['alunoEstudantedoNES', 'diisciplina', 'status', 'nota_finalfinal']
        labels = {
            'alunoEstudantedoNES': 'Aluno',
            'diisciplina': 'Disciplina',
            'status': 'Situação',
            'nota_finalfinal': 'Nota final (0.0 a 10.0)',
        }

    def clean_nota_finalfinal(self):
        nota = self.cleaned_data.get('nota_finalfinal')
        if nota is not None and (nota < 0 or nota > 10):
            raise forms.ValidationError('A nota final deve estar entre 0.0 e 10.0.')
        return nota
