from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


class Diisciplina(models.Model):
    nome = models.CharField(max_length=120)
    codigo = models.CharField(max_length=20, unique=True)
    carga_horaria_dele = models.PositiveIntegerField(default=60)
    ativa = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.codigo} - {self.nome}"


class alunoEstudantedoNES(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil_do_aluno_do_NES')
    matricula = models.CharField(max_length=20, unique=True)
    curso = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.usuario.get_full_name() or self.usuario.username} ({self.matricula})"


class Matricula(models.Model):
    STATUS_CHOICES = [
        ('CUSANDO', 'Cusando'),
        ('APROVADO', 'Aprovado'),
        ('REPROVADO', 'Reprovado'),
        ('TRANCADO', 'Trancado'),
    ]

    alunoEstudantedoNES = models.ForeignKey(alunoEstudantedoNES, on_delete=models.CASCADE, related_name='matriculas')
    diisciplina = models.ForeignKey(Diisciplina, on_delete=models.CASCADE, related_name='matriculas')
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='CUSANDO')
    nota_finalfinal = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True)
    data_matricula = models.DateField(auto_now_add=True)

    class Meta:
        unique_together = ('alunoEstudantedoNES', 'diisciplina')

    def clean(self):
        if self.nota_finalfinal is not None and (self.nota_finalfinal < 0 or self.nota_finalfinal > 10):
            raise ValidationError({'nota_final_dele': 'Nota final dele e pra esta entre o 0.0 e 10.0. '})

    def __str__(self):
        return f"{self.alunoEstudantedoNES.matricula} -> {self.diisciplina.codigo} ({self.status})"
