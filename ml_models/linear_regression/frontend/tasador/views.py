import math

import requests
from django.conf import settings
from django.shortcuts import render


def index(request):
    contexto = {"area_ingresada": "", "area_m2": None, "precio": None, "error": None}

    if request.method == "POST":
        texto = (request.POST.get("area_m2") or "").strip()
        contexto["area_ingresada"] = texto.replace(",", ".")

        try:
            area = float(texto.replace(",", "."))
        except ValueError:
            contexto["error"] = "Ingresa un número válido para el área (ejemplo: 85.5)."
            return render(request, "tasador/index.html", contexto)

        if not math.isfinite(area) or area <= 0 or area > 10000:
            contexto["error"] = "El área debe ser mayor que 0 y máximo 10000 m²."
            return render(request, "tasador/index.html", contexto)

        try:
            respuesta = requests.post(
                f"{settings.BACKEND_URL}/predict",
                json={"area_m2": area},
                timeout=15,
            )
            respuesta.raise_for_status()
            datos = respuesta.json()
            contexto["area_m2"] = f"{datos['area_m2']:g}".replace(".", ",")
            contexto["precio"] = datos["precio_estimado_cop"]
        except requests.RequestException:
            contexto["error"] = "No se pudo conectar con la API de predicción. Verifica que el backend esté activo."
        except (KeyError, ValueError):
            contexto["error"] = "La API respondió con un formato inesperado."

    return render(request, "tasador/index.html", contexto)
