#!/usr/bin/env python3
import argparse
import random
import string
import sys

def generar_contraseña(longitud, mayus, numeros, simbolos):
    chars = list(string.ascii_lowercase)

    if mayus:
        chars += list(string.ascii_uppercase)
    if numeros:
        chars += list(string.digits)
    if simbolos:
        chars += list("!@#$%^&*()_-=+[]{};:,.<>?/")

    if not chars:
        print("❗ Debes seleccionar al menos un tipo de carácter.")
        sys.exit(1)

    return ''.join(random.choice(chars) for _ in range(longitud))

def main():
    parser = argparse.ArgumentParser(
        prog="password-gen",
        description="Generador de contraseñas seguras"
    )
    parser.add_argument(
        "-l", "--length", type=int, default=12,
        help="Longitud de la contraseña (por defecto: 12)"
    )
    parser.add_argument(
        "-m", "--mayus", action="store_true",
        help="Incluir letras MAYÚSCULAS"
    )
    parser.add_argument(
        "-n", "--numeros", action="store_true",
        help="Incluir números"
    )
    parser.add_argument(
        "-s", "--simbolos", action="store_true",
        help="Incluir símbolos (!@#$...)"
    )

    args = parser.parse_args()
    contraseña = generar_contraseña(args.length, args.mayus, args.numeros, args.simbolos)
    print(f"🔐 Contraseña generada: {contraseña}")

if __name__ == "__main__":
    main()
