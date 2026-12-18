from django.db import models
from django.conf import settings
from django.core.validators import MinLengthValidator, MinValueValidator, MaxValueValidator, FileExtensionValidator
from .validators import validate_future_date, validate_file_size

# Create your models here.
class Event(models.Model):
    title = models.CharField("título", max_length=100, validators=[MinLengthValidator(5)])
    date = models.DateField("data", validators=[validate_future_date])
    capacity = models.PositiveIntegerField("capacidade", validators=[MinValueValidator(1), MaxValueValidator(500)])
    is_online = models.BooleanField("online", default=False)
    link = models.URLField("link", blank=True)
    banner = models.ImageField("banner", upload_to="event/banners/", validators=[validate_file_size, FileExtensionValidator(['jpg', 'jpeg', 'png'])], null=True, blank=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name='Autor', on_delete=models.CASCADE, null=True)

    class Meta:
        verbose_name = 'Evento'
        verbose_name_plural = 'Eventos'
        ordering = ['title']

    def __str__(self):
        return f"{self.title} {self.date}"

class Ticket(models.Model):
    event = models.ForeignKey(Event, verbose_name='evento', on_delete=models.CASCADE, related_name='tickets')
    name = models.CharField('nome', max_length=50)
    price = models.DecimalField('preco', max_digits=8, decimal_places=2, validators=([MinValueValidator(0)]))

    class Meta:
        verbose_name = 'Ingresso'
        verbose_name_plural = 'Ingressos'
        ordering = ['name']

    def __str__(self):
        return f"{self.event} {self.name} {self.price}"