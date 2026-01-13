from django.db import models

class Moto(models.Model):
    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100)
    placa = models.CharField(max_length=20, unique=True)
    propietario = models.CharField(max_length=150)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.marca} {self.modelo} - {self.placa}"


class Servicio(models.Model):
    moto = models.ForeignKey(Moto, on_delete=models.CASCADE, related_name='servicios')
    kilometraje = models.IntegerField()
    mes_servicio = models.CharField(max_length=20)
    ajuste_tuercas = models.BooleanField()
    observaciones = models.TextField(blank=True)
    fecha_servicio = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Servicio {self.mes_servicio} - {self.moto.placa}"


class Garantia(models.Model):
    moto = models.ForeignKey(Moto, on_delete=models.CASCADE, related_name='garantias')
    servicio = models.ForeignKey(
        Servicio, on_delete=models.SET_NULL, null=True, blank=True
    )
    descripcion_falla = models.TextField()
    estado = models.CharField(
        max_length=20,
        choices=[
            ('En revisión', 'En revisión'),
            ('Aceptada', 'Aceptada'),
            ('Rechazada', 'Rechazada')
        ],
        default='En revisión'
    )
    fecha_reporte = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Garantía {self.moto.placa} - {self.estado}"
