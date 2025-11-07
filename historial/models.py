from django.db import models

class Cliente(models.Model):
    # ficha del paciente
    nombre = models.CharField(max_length=200)
    documento = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} (id:{self.pk})"


class HistorialMedico(models.Model):
    paciente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='historiales', null=True, blank=True)

    descripcion = models.TextField()
    fecha = models.DateField()

    def __str__(self):
        return f"Historial {self.pk} - {self.paciente.nombre} - {self.fecha}"


class Cita(models.Model):
    paciente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='historiales', null=True, blank=True)

    descripcion = models.TextField()
    fecha = models.DateField()

    def __str__(self):
        return f"Cita {self.pk} - {self.paciente.nombre} - {self.fecha}"


class Receta(models.Model):
    paciente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='historiales', null=True, blank=True)

    descripcion = models.TextField()
    fecha = models.DateField()

    def __str__(self):
        return f"Receta {self.pk} - {self.paciente.nombre} - {self.fecha}"
