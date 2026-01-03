from django.db import models


class MedicaoLatencia(models.Model):
    destino = models.CharField(max_length=100)
    latencia_ms = models.FloatField()
    data_hora = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.destino} - {self.latencia_ms} ms"
