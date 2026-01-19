from Gestor_Contactos import GestorContactos, Contacto

# ---------- Funciones de validación ----------

def pedir_no_vacio(mensaje: str) -> str:
    while True:
        valor = input(mensaje).strip()
        if valor != "":
            return valor
        print("Error: este campo no puede estar vacío.")


def pedir_telefono_9(mensaje: str) -> str:
    while True:
        telefono = input(mensaje).strip()
        if telefono == "":
            print("Error: el teléfono no puede estar vacío.")
            continue
        if len(telefono) != 9 or not telefono.isdigit():
            print("Error: el teléfono debe ser un número de 9 dígitos.")
            continue
        return telefono


# ---------- Opciones del menú ----------

def agregar_contacto_ui(gestor: GestorContactos) -> None:
    print("\n--- Agregar contacto ---")

    nombre = pedir_no_vacio("Nombre: ")
    telefono = pedir_telefono_9("Teléfono (9 dígitos): ")
    correo = pedir_no_vacio("Correo: ")
    direccion = pedir_no_vacio("Dirección: ")

    resultado = gestor.agregar_contacto(nombre, telefono, correo, direccion)
    print(resultado)


def buscar_contacto_ui(gestor: GestorContactos) -> None:
    print("\n--- Buscar contacto ---")

    telefono = pedir_telefono_9("Teléfono (9 dígitos): ")
    resultado = gestor.buscar_contacto(telefono)

    if hasattr(resultado, "mostrar_contacto"):
        print(resultado.mostrar_contacto())
    else:
        print(resultado)


def editar_contacto_ui(gestor: GestorContactos) -> None:
    print("\n--- Editar contacto ---")

    telefono = pedir_telefono_9("Teléfono actual: ")

    print("Deje el campo vacío si no desea modificarlo.")

    nombre = input("Nuevo nombre: ").strip()
    correo = input("Nuevo correo: ").strip()
    direccion = input("Nueva dirección: ").strip()
    nuevo_telefono = input("Nuevo teléfono (9 dígitos): ").strip()

    # Convertir strings vacíos a None
    nombre = nombre if nombre != "" else None
    correo = correo if correo != "" else None
    direccion = direccion if direccion != "" else None
    nuevo_telefono = nuevo_telefono if nuevo_telefono != "" else None

    resultado = gestor.editar_contacto(
        telefono=telefono,
        nombre=nombre,
        nuevo_telefono=nuevo_telefono,
        correo=correo,
        direccion=direccion
    )

    print(resultado)


def eliminar_contacto_ui(gestor: GestorContactos) -> None:
    print("\n--- Eliminar contacto ---")

    telefono = pedir_telefono_9("Teléfono (9 dígitos): ")
    resultado = gestor.eliminar_contacto(telefono)
    print(resultado)


# ---------- Menú principal ----------

def mostrar_menu() -> None:
    print("\n=== MENÚ GESTIÓN DE CONTACTOS ===")
    print("1. Agregar contacto")
    print("2. Buscar contacto")
    print("3. Editar contacto")
    print("4. Eliminar contacto")
    print("0. Salir")


def main():
    gestor = GestorContactos()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            agregar_contacto_ui(gestor)
        elif opcion == "2":
            buscar_contacto_ui(gestor)
        elif opcion == "3":
            editar_contacto_ui(gestor)
        elif opcion == "4":
            eliminar_contacto_ui(gestor)
        elif opcion == "0":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    main()