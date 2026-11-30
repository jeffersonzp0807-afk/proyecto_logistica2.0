from rest_framework import status
from rest_framework.test import APITestCase

from .exceptions import TransicionEstadoInvalidaError
from .models import CANCELADO, CREADO, EN_BODEGA, EN_RUTA, ENTREGADO, Paquete


class PaquetePersona3Tests(APITestCase):
    def setUp(self):
        self.base_url = "/api/paquetes/"
        self.payload = {
            "codigo": "PKG-1001",
            "destinatario": "Ana Perez",
            "direccion_destino": "Calle 50 # 40-20, Medellin",
        }

    def _crear_paquete(self, codigo="PKG-1001"):
        data = {**self.payload, "codigo": codigo}
        response = self.client.post(self.base_url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["estado"], CREADO)
        return response.data["id"], Paquete.objects.get(id=response.data["id"])

    def test_paquete_nace_en_creado(self):
        _, paquete = self._crear_paquete("PKG-NACER")
        self.assertEqual(paquete.estado, CREADO)

    def test_bloquea_patch_modificando_estado(self):
        paquete_id, paquete = self._crear_paquete("PKG-PATCH")
        url = f"{self.base_url}{paquete_id}/"

        response = self.client.patch(url, {"estado": ENTREGADO}, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        paquete.refresh_from_db()
        self.assertEqual(paquete.estado, CREADO)

    def test_salto_ilegal_en_modelo_lanza_excepcion(self):
        _, paquete = self._crear_paquete("PKG-SALTO")

        with self.assertRaises(TransicionEstadoInvalidaError):
            paquete.transicionar_a(ENTREGADO)

        paquete.refresh_from_db()
        self.assertEqual(paquete.estado, CREADO)

    def test_cancelar_desde_creado_retorna_200(self):
        paquete_id, paquete = self._crear_paquete("PKG-CANC-CREADO")
        url = f"{self.base_url}{paquete_id}/cancelar/"

        response = self.client.post(url, format="json")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["estado"], CANCELADO)
        paquete.refresh_from_db()
        self.assertEqual(paquete.estado, CANCELADO)

    def test_cancelar_desde_en_bodega_retorna_200(self):
        paquete_id, paquete = self._crear_paquete("PKG-CANC-BODEGA")
        paquete._estado = EN_BODEGA
        paquete.save(update_fields=["_estado"])

        url = f"{self.base_url}{paquete_id}/cancelar/"
        response = self.client.post(url, format="json")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["estado"], CANCELADO)
        paquete.refresh_from_db()
        self.assertEqual(paquete.estado, CANCELADO)

    def test_rechaza_cancelar_en_ruta_y_estados_finales(self):
        paquete_id, paquete = self._crear_paquete("PKG-CANC-RUTA")
        paquete._estado = EN_RUTA
        paquete.save(update_fields=["_estado"])

        response_ruta = self.client.post(f"{self.base_url}{paquete_id}/cancelar/", format="json")
        self.assertEqual(response_ruta.status_code, status.HTTP_400_BAD_REQUEST)
        paquete.refresh_from_db()
        self.assertEqual(paquete.estado, EN_RUTA)

        paquete._estado = CANCELADO
        paquete.save(update_fields=["_estado"])
        response_cancelado = self.client.post(f"{self.base_url}{paquete_id}/cancelar/", format="json")
        self.assertEqual(response_cancelado.status_code, status.HTTP_400_BAD_REQUEST)

        paquete._estado = ENTREGADO
        paquete.save(update_fields=["_estado"])
        response_entregado = self.client.post(f"{self.base_url}{paquete_id}/cancelar/", format="json")
        self.assertEqual(response_entregado.status_code, status.HTTP_400_BAD_REQUEST)