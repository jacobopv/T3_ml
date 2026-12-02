from unittest.mock import MagicMock, patch

import requests
from django.test import TestCase, override_settings


@override_settings(BACKEND_URL="http://api.test")
class IndexTests(TestCase):
    def test_get_muestra_el_formulario(self):
        r = self.client.get("/")
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Tasador de Viviendas")
        self.assertNotContains(r, "Predicción Exitosa")

    @patch("tasador.views.requests.post")
    def test_post_valido_muestra_precio_en_formato_colombiano(self, post):
        respuesta = MagicMock()
        respuesta.json.return_value = {"area_m2": 85.5, "precio_estimado_cop": 1234567890.5}
        post.return_value = respuesta
        r = self.client.post("/", {"area_m2": "85,5"})
        post.assert_called_once()
        self.assertEqual(post.call_args.args[0], "http://api.test/predict")
        self.assertEqual(post.call_args.kwargs["json"], {"area_m2": 85.5})
        self.assertContains(r, "$1.234.567.890,50 COP")
        self.assertContains(r, "85,5 m²")

    def test_post_texto_invalido(self):
        r = self.client.post("/", {"area_m2": "abc"})
        self.assertContains(r, "número válido")

    def test_post_fuera_de_rango(self):
        for valor in ("0", "-5", "10001", "nan", "inf"):
            r = self.client.post("/", {"area_m2": valor})
            self.assertContains(r, "mayor que 0")

    @patch("tasador.views.requests.post", side_effect=requests.ConnectionError)
    def test_backend_caido(self, post):
        r = self.client.post("/", {"area_m2": "90"})
        self.assertContains(r, "No se pudo conectar")
