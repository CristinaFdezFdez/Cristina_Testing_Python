"""
Módulo: charfun.py

Descripción:
Comprueba si una cadena de texto es un palíndromo,
ignorando espacios, signos de puntuación, mayúsculas,
minúsculas y marcas diacríticas.

Autora: Cristina Fernández
"""

import unicodedata


def esPalindromo(cadena):
    """
    Comprueba si una cadena es palíndroma.

    Devuelve True si es palíndroma y False en caso contrario.
    Lanza TypeError si el argumento no es una cadena.
    """

    if not isinstance(cadena, str):
        raise TypeError("El argumento debe ser una cadena de texto")

    # Convertir a minúsculas y separar las tildes.
    texto = unicodedata.normalize("NFKD", cadena.casefold())

    # Eliminar espacios, signos y marcas diacríticas.
    cadena_limpia = "".join(
        caracter
        for caracter in texto
        if caracter.isalnum()
        and not unicodedata.category(caracter).startswith("M")
    )

    # Comparar la cadena con su versión invertida.
    return cadena_limpia == cadena_limpia[::-1]


def main():
    """Solicita frases al usuario hasta que escriba 'salir'."""

    while True:
        frase = input("Introduce una frase (o escribe 'salir'): ")

        if frase.strip().casefold() == "salir":
            print("Programa finalizado.")
            break

        if esPalindromo(frase):
            print("La frase es palíndroma.")
        else:
            print("La frase no es palíndroma.")


if __name__ == "__main__":
    main()
