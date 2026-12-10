from django.core.exceptions import ValidationError
from django.utils import timezone

def validate_future_date(value):
    if timezone.localdate() > value:
        raise ValidationError(
            "A data informada não pode estar no passado: %(value)s ",
            params={'value': value}
        )