# Testing en Python 3 – Comprobación de palíndromos

**Autora:** Cristina Fernández  
**Módulo:** Puesta en Producción Segura  
**Lenguaje:** Python 3

## 1. Descripción del proyecto

Este proyecto consiste en desarrollar una aplicación en Python 3 que permite comprobar si una frase es un palíndromo.

Una frase se considera palíndroma cuando se lee igual de izquierda a derecha que de derecha a izquierda, ignorando los espacios, los signos de puntuación, las tildes y las diferencias entre mayúsculas y minúsculas.

El programa permite introducir varias frases y finaliza cuando el usuario escribe `salir`.

## 2. Estructura del proyecto

```text
Cristina_Testing_Python/
├── src/
│   └── palindromos/
│       ├── __init__.py
│       └── charfun.py
├── tests/
│   ├── __init__.py
│   └── test_charfun.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## 3. Requisitos

- Python 3.
- No necesita instalar librerías externas.
- Se utiliza `unicodedata` para normalizar el texto.
- Se utiliza `unittest` para realizar las pruebas unitarias.

## 4. Preparación del entorno

Crear el entorno virtual:

```bash
python3 -m venv .venv
```

Activarlo en Kali Linux:

```bash
source .venv/bin/activate
```

## 5. Ejecución del programa

Desde la carpeta raíz del proyecto:

```bash
PYTHONPATH=src python3 -m palindromos.charfun
```

Para finalizar el programa, introducir:

```text
salir
```

## 6. Ejecución de las pruebas

Para ejecutar las pruebas unitarias:

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

Las pruebas comprueban frases palíndromas, frases que no lo son, el tratamiento de mayúsculas, espacios y signos de puntuación, así como la validación de argumentos incorrectos.

## 7. Autora

Cristina Fernández

Actividad de evaluación: Testing en Python 3.