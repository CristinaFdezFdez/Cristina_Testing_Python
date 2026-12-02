"""
Pruebas unitarias del módulo charfun.py.

Comprueba el funcionamiento de esPalindromo()
mediante diferentes casos de prueba.

Autora: Cristina Fernández
"""

import unittest

from palindromos.charfun import esPalindromo


class TestEsPalindromo(unittest.TestCase):
    """Pruebas de la función esPalindromo()."""

    def test_frases_palindromas(self):
        """Comprueba frases y cadenas que deben ser palíndromas."""

        casos = [
            "Anita lava la tina",
            "Dábale arroz a la zorra el abad",
            "A mamá Roma le aviva el amor a mamá",
            "La ruta nos aportó otro paso natural",
            "12321",
            "Áá",
            "Año",
            "",
            "!!!",
        ]

        for frase in casos:
            with self.subTest(frase=frase):
                self.assertEqual(esPalindromo(frase), True)

    def test_frases_no_palindromas(self):
        """Comprueba frases que no deben ser palíndromas."""

        casos = [
            "Hola mundo",
            "Python",
            "12345",
            "Anita lava la tina y juega",
            "Casa",
        ]

        for frase in casos:
            with self.subTest(frase=frase):
                self.assertEqual(esPalindromo(frase), False)

    def test_ignora_mayusculas_espacios_y_puntuacion(self):
        """Comprueba que se ignoren mayúsculas, espacios y signos."""

        casos = [
            ("A man, a plan, a canal: Panama!", True),
            ("¿Acaso hubo búhos acá?", True),
            ("Esto, no es un palíndromo.", False),
            ("Dábale arroz a la zorra el abad.", True),
        ]

        for frase, esperado in casos:
            with self.subTest(frase=frase):
                self.assertEqual(esPalindromo(frase), esperado)

    def test_rechaza_argumentos_que_no_son_cadenas(self):
        """Comprueba que los tipos incorrectos produzcan TypeError."""

        casos = [None, 123, 12.5, True, ["ana"], ("ana",), {"texto": "ana"}]

        for valor in casos:
            with self.subTest(valor=valor):
                with self.assertRaises(TypeError):
                    esPalindromo(valor)


if __name__ == "__main__":
    unittest.main()
