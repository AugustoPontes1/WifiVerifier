from django.shortcuts import render, redirect

import subprocess
import random
import time
import re

from .models import MedicaoLatencia


def gerar_latencia_ruidosa(latencia_real):
    ruido = random.uniform(-10, 200)
    return max(latencia_real + ruido, 1)


def medir_latencia(destino):
    try:
        resultado = subprocess.run(
            ["ping", "-c", "1", destino],  # 👈 Linux / WSL
            capture_output=True,
            text=True,
            timeout=5
        )

        match = re.search(r'time[=<]([\d\.]+)\s*ms|tempo[=<]([\d\.]+)\s*ms', resultado.stdout)
        if match:
            return float(match.group(1))

    except Exception as e:
        print("Erro no ping:", e)

    return None

# AQUI O RUIDO É SIMULADO E NÃO REAL
def home(request):
    if request.method == "POST":
        destino = request.POST.get("destino")

        if destino:
            # 🧹 LIMPA MEDIÇÕES ANTERIORES DESSE DESTINO
            MedicaoLatencia.objects.filter(destino=destino).delete()

            # 🔁 mede por 30 segundos
            for _ in range(30):
                latencia = medir_latencia(destino)

                if latencia is not None:
                    latencia_ruidosa = round(gerar_latencia_ruidosa(latencia), 2)

                    MedicaoLatencia.objects.create(
                        destino=destino,
                        latencia_ms=latencia_ruidosa
                    )

                time.sleep(1)

        return redirect("resultados")

    return render(request, "home.html")

def resultados(request):
    medicoes = MedicaoLatencia.objects.all().order_by("data_hora")

    context = {
        "medicoes": medicoes
    }
    return render(request, "resultados.html", context)


def conceitos(request):
    return render(request, "conceitos.html")


def metodologia(request):
    return render(request, "metodologia.html")
