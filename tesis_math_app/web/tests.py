"""Pruebas de la aplicación web: acceso, registro e inicio de sesión."""
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class AccesoTests(TestCase):

    def test_simulador_exige_iniciar_sesion(self):
        respuesta = self.client.get(reverse('simulador'))
        self.assertEqual(respuesta.status_code, 302)
        self.assertIn(reverse('login'), respuesta['Location'])

    def test_registro_crea_usuario_con_rol(self):
        datos = {
            'email': 'estudiante@ejemplo.com', 'nombres': 'Ana', 'apellidos': 'Pérez',
            'rol': 'ESTUDIANTE', 'password1': 'Fluidos-2026*', 'password2': 'Fluidos-2026*',
        }
        self.client.post(reverse('registro'), datos)
        usuario = get_user_model().objects.get(email='estudiante@ejemplo.com')
        self.assertEqual(usuario.rol, 'ESTUDIANTE')

    def test_inicio_de_sesion_con_correo(self):
        get_user_model().objects.create_user(
            email='profe@ejemplo.com', password='Fluidos-2026*', nombres='Luis', apellidos='Gómez')
        respuesta = self.client.post(reverse('login'), {
            'username': 'profe@ejemplo.com', 'password': 'Fluidos-2026*'})
        self.assertRedirects(respuesta, reverse('simulador'))
