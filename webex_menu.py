import requests

BASE_URL = "https://webexapis.com/v1"


def get_headers(token: str) -> dict:
    return {
        "Authorization": f"Bearer {token.strip()}",
        "Content-Type": "application/json",
    }


def list_rooms(headers: dict) -> None:
    response = requests.get(f"{BASE_URL}/rooms", headers=headers, timeout=15)
    if response.status_code == 200:
        rooms = response.json().get("items", [])
        if not rooms:
            print("No hay salas disponibles.")
            return
        print("\n--- Salas en Webex ---")
        for room in rooms:
            print(f"Titulo: {room.get('title')} | ID: {room.get('id')}")
    else:
        print(f"Error al listar salas ({response.status_code}): {response.text}")


def create_room(headers: dict) -> None:
    title = input("Nombre de la nueva sala: ").strip()
    if not title:
        print("El nombre de la sala no puede estar vacio.")
        return

    payload = {"title": title}
    response = requests.post(
        f"{BASE_URL}/rooms", headers=headers, json=payload, timeout=15
    )
    if response.status_code in (200, 201):
        data = response.json()
        print("\nSala creada con exito.")
        print(f"Titulo: {data.get('title')}")
        print(f"Room ID: {data.get('id')}")
    else:
        print(f"Error al crear sala ({response.status_code}): {response.text}")


def add_member(headers: dict) -> None:
    room_id = input("ID de la sala (roomId): ").strip()
    email = input("Correo del miembro a agregar: ").strip()
    mod_input = input("Es moderador? (s/n): ").strip().lower()
    is_moderator = mod_input == "s"

    payload = {
        "roomId": room_id,
        "personEmail": email,
        "isModerator": is_moderator,
    }
    response = requests.post(
        f"{BASE_URL}/memberships", headers=headers, json=payload, timeout=15
    )
    if response.status_code in (200, 201):
        print("Miembro agregado correctamente.")
    else:
        print(f"Error al agregar miembro ({response.status_code}): {response.text}")


def send_message(headers: dict) -> None:
    room_id = input("ID de la sala (roomId): ").strip()
    text = input("Mensaje a enviar: ").strip()
    if not text:
        print("El mensaje no puede estar vacio.")
        return

    payload = {"roomId": room_id, "text": text}
    response = requests.post(
        f"{BASE_URL}/messages", headers=headers, json=payload, timeout=15
    )
    if response.status_code in (200, 201):
        print("Mensaje enviado con exito.")
    else:
        print(f"Error al enviar mensaje ({response.status_code}): {response.text}")


def main() -> None:
    print("=== NOVA Solutions - Menu Webex API ===")
    token = input("Pega tu Webex Token (sin 'Bearer '): ").strip()
    if not token:
        print("Token vacio. Saliendo...")
        return

    headers = get_headers(token)

    while True:
        print("\nOpciones:")
        print("1. Listar salas")
        print("2. Crear sala")
        print("3. Agregar miembro a una sala")
        print("4. Enviar mensaje a una sala")
        print("5. Salir")

        option = input("Elige una opcion (1-5): ").strip()

        if option == "1":
            list_rooms(headers)
        elif option == "2":
            create_room(headers)
        elif option == "3":
            add_member(headers)
        elif option == "4":
            send_message(headers)
        elif option == "5":
            print("Cerrando menu...")
            break
        else:
            print("Opcion no valida. Intenta nuevamente.")


if __name__ == "__main__":
    main()