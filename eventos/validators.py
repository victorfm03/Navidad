from django.core.exceptions import ValidationError
def validar_telefono(valor):
    if len(valor) != 9:
        raise ValidationError("El teléfono debe tener 9 dígitos.")

    if not valor.isdigit():
        raise ValidationError("El teléfono solo puede contener números.")

    if valor[0] not in "6789":
        raise ValidationError("El teléfono debe empezar por 6, 7, 8 o 9.")