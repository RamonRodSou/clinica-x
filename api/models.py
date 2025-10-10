from django.db import models
from django.contrib.auth.models import User, AbstractUser
from django.conf import settings  

class PDFReport(models.Model):
    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)
    file_name = models.CharField(max_length=255)
    json_result = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"Relatório '{self.file_name}' enviado por {self.uploaded_by.username if self.uploaded_by else 'Desconhecido'}"


class CustomUser(AbstractUser):
    # Remover first_name e last_name se não usar
    first_name = None
    last_name = None

    nome = models.CharField(max_length=255, blank=True)
    crm = models.CharField("CRM", max_length=50, blank=True)
    clinica = models.CharField("Clínica", max_length=255, blank=True)
    
    # Login pelo username
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']  # email será obrigatório mas não para login

    def __str__(self):
        return self.username