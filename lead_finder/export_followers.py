"""Export usernames from an Instagram account you are authorized to analyze."""
import argparse
import csv
import re
from getpass import getpass
from pathlib import Path


def normalize_username(value):
    value = value.strip().removeprefix("@")
    if not re.fullmatch(r"[A-Za-z0-9_.]{1,30}", value):
        raise ValueError("Nombre de usuario inválido")
    return value


def main():
    parser = argparse.ArgumentParser(description="Exportación autorizada de seguidores")
    parser.add_argument("target", help="Cuenta autorizada de origen")
    parser.add_argument("--limit", type=int, default=50, choices=range(1, 101), metavar="1-100")
    parser.add_argument("--output", type=Path, default=Path.home() / "instagram-followers.csv")
    args = parser.parse_args()
    try:
        target = normalize_username(args.target)
    except ValueError as exc:
        parser.error(str(exc))
    if args.output.exists():
        parser.error("El archivo de salida ya existe. Selecciona otra ruta.")
    if input("¿Tienes autorización para esta consulta? [s/N]: ").strip().lower() != "s":
        return 1
    try:
        from instagrapi import Client
        login = normalize_username(input("Tu usuario de Instagram: "))
        password = getpass("Contraseña (no se guarda): ")
        client = Client()
        if not client.login(login, password):
            print("Autenticación no completada. Operación detenida.")
            return 1
        target_id = client.user_id_from_username(target)
        followers = client.user_followers(target_id, amount=args.limit)
    except Exception as exc:
        print(f"Consulta detenida: {type(exc).__name__}. No se harán reintentos automáticos.")
        return 1
    names = set()
    for user in followers.values():
        try:
            names.add(normalize_username(user.username).lower())
        except (AttributeError, ValueError, TypeError):
            continue
    try:
        with args.output.open("x", encoding="utf-8-sig", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["username", "profile_url", "source"])
            for name in sorted(names)[:args.limit]:
                writer.writerow([name, f"https://www.instagram.com/{name}/", target])
    except OSError as exc:
        print(f"No se pudo escribir el CSV: {type(exc).__name__}")
        return 1
    print(f"CSV guardado: {args.output} ({min(len(names), args.limit)} usuarios).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
