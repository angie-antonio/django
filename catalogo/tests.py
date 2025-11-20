from django.test import TestCase
from django.urls import reverse
from catalogo.models import Producto, Marca, Categoria


class ProductoViewsTests(TestCase):

    def setUp(self):
        self.marca = Marca.objects.create(nombre="Nike")
        self.categoria = Categoria.objects.create(nombre="Camisetas")

        self.producto = Producto.objects.create(
            nombre="Camiseta Running",
            descripcion="Tela deportiva",
            marca=self.marca,
            categoria=self.categoria,
            precio=120000,
            slug="camiseta-running"
        )

    # Test lista de productos
    def test_producto_lista_status_200(self):
        url = reverse("catalogo:producto_lista")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    # Test detalle de producto correcto
    def test_producto_detalle_status_200(self):
        url = reverse("catalogo:producto_detalle", args=[self.producto.slug])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    # Test detalle de producto con slug inexistente
    def test_producto_detalle_404(self):
        url = reverse("catalogo:producto_detalle", args=["no-existe"])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    # Test creación de producto por POST
    def test_producto_crear_post(self):
        url = reverse("catalogo:producto_crear")
        data = {
            "nombre": "Sudadera",
            "descripcion": "Sudadera deportiva",
            "marca": self.marca.id,
            "categoria": self.categoria.id,
            "precio": "150000",
            "slug": "sudadera"
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 302)  # Redirección OK
        self.assertTrue(Producto.objects.filter(slug="sudadera").exists())
