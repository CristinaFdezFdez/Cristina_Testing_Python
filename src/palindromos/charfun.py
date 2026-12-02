
import unicodedata


def esPalindromo(cadena):
    """Comprueba si una cadena es palíndroma."""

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
