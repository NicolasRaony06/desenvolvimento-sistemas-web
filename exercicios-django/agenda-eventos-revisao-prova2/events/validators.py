from django.core.exceptions import ValidationError
from django.utils import timezone

def validate_future_date(value):
    if timezone.localdate() > value:
        raise ValidationError(
            "A data informada não pode estar no passado: %(value)s ",
            params={'value': value}
        )

def validate_file_size(value):
    max_mb = 2
    if value.size > max_mb * 1024 * 1024:
        raise ValidationError(
            "O tamanho do arquivo não pode exceder %(value)smb",
            params={'value': max_mb}
        ) 