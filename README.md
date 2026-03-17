# Hello World Professional

Ez egy professzionális "Hello, World!" Python alkalmazás, amely moduláris felépítéssel, naplózással, parancssori argumentumokkal és egységtesztekkel rendelkezik.

## Funkciók

- Egyéni név megadása parancssori argumentumként.
- Részletes naplózási lehetőség (`--verbose`).
- Automatizált tesztek `pytest` használatával.
- Szabványos Python csomagstruktúra.

## Telepítés

A projektet fejlesztői módban az alábbi parancssal telepítheti:

```bash
pip install -e .
```

## Használat

A telepítés után az alkalmazást a `hello-world` paranccsal futtathatja:

```bash
hello-world --name "Jules"
```

Vagy közvetlenül a forráskódból:

```bash
PYTHONPATH=src python3 src/hello_world/main.py --name "Jules" --verbose
```

## Tesztelés

A tesztek futtatásához használja a `pytest` parancsot:

```bash
PYTHONPATH=src pytest
```
