"""Pruebas unitarias de esPalindromo."""

import unittest

from palindromos.charfun import esPalindromo


class TestEsPalindromo(unittest.TestCase):

    def test_frases_palindromas(self):
        casos = [
            "Anita lava la tina",
            "Dábale arroz a la zorra el abad",
            "A mamá Roma le aviva el amor a mamá",
            "La ruta nos aportó otro paso natural",
            "12321",
            "Áá",
            "",
            "!!!",
        ]

        for frase in casos:
            with self.subTest(frase=frase):
                self.assertEqual(esPalindromo(frase), True)

    def test_frases_no_palindromas(self):
        casos = [
            "Hola mundo",
            "Python",
            "12345",
            "Anita lava la tina y juega",
        ]

        for frase in casos:
            with self.subTest(frase=frase):
                self.assertEqual(esPalindromo(frase), False)

    def test_ignora_mayusculas_espacios_y_puntuacion(self):
        casos = [
            ("A man, a plan, a canal: Panama!", True),
            ("¿Acaso hubo búhos acá?", True),
            ("Esto, no es un palíndromo.", False),
        ]

        for frase, esperado in casos:
            with self.subTest(frase=frase):
                self.assertEqual(esPalindromo(frase), esperado)

    def test_rechaza_argumentos_que_no_son_cadenas(self):
        casos = [None, 123, 12.5, True, ["ana"]]

        for valor in casos:
            with self.subTest(valor=valor):
                with self.assertRaises(TypeError):
                    esPalindromo(valor)


if __name__ == "__main__":
    unittest.main()