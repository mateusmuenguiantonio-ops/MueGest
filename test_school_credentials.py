import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','muegest.settings')
import django
django.setup()
from django.contrib.auth.models import User
from django.test import Client
from django.utils import timezone
from escola.models import EscolaRegistada, Licenca, Perfil
from escola.forms import EscolaRegistadaForm

User.objects.filter(username__in=['qa_school_owner','qa_school_admin']).delete()
EscolaRegistada.objects.filter(codigo='QA-ESC-CRED').delete()
owner = User.objects.create_user('qa_school_owner', password='senha123')
Perfil.objects.update_or_create(utilizador=owner, defaults={'papel': Perfil.PROPRIETARIO})
form = EscolaRegistadaForm(data={'codigo':'QA-ESC-CRED','nome':'Escola QA Credenciais','provincia':'Luanda','endereco':'Rua QA','telefone':'900000000','email':'qa@escola.test','responsavel':'Responsável QA','activa':'on','administrador_utilizador':'qa_school_admin','administrador_email':'admin@escola.test','administrador_senha':'senha123'})
assert form.is_valid(), form.errors
school = form.save()
admin = User.objects.create_user('qa_school_admin', password='senha123', email='admin@escola.test')
school.administrador = admin
school.save(update_fields=['administrador'])
Perfil.objects.update_or_create(utilizador=admin, defaults={'papel': Perfil.ADMIN})
client = Client()
assert client.login(username='qa_school_admin', password='senha123')
assert admin.escola_administrada.pk == school.pk
assert admin.perfil.papel == Perfil.ADMIN
print('OK: credencial própria da escola e vínculo do administrador')
admin.delete(); owner.delete(); school.delete()
