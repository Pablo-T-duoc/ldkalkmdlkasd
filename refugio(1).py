def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar mascota")
    print("2. Buscar mascota")
    print("3. Eliminar mascota")
    print("4. Actualizar estado")
    print("5. Mostrar mascotas")
    print("6. Salir")
    print("====================================")


def leer_opcion():
    while True:
        try:
            opcion = int(input("Elige una opción del 1 al 6: "))
        except ValueError:
            print("Ingresa un número entero.")
            continue
        if 1 <= opcion <= 6:
            return opcion
        print("La opción debe estar entre 1 y 6.")


def validar_nombre(nombre):
    return bool(nombre.strip())


def validar_edad(edad):
    return isinstance(edad, int) and edad > 0


def validar_peso(peso):
    return 0 < peso < float("inf")


def agregar_mascota(mascotas):
    nombre = input("Nombre de la mascota: ")
    if not validar_nombre(nombre):
        print("El nombre no puede quedar en blanco.")
        return

    try:
        edad = int(input("Edad en años: "))
    except ValueError:
        print("Ingresa la edad como número entero.")
        return
    if not validar_edad(edad):
        print("La edad debe ser mayor que cero.")
        return

    try:
        peso = float(input("Peso en kilogramos: ").replace(",", "."))
    except ValueError:
        print("Ingresa un peso numérico, por ejemplo 8,5.")
        return
    if not validar_peso(peso):
        print("El peso debe ser un número finito mayor que cero.")
        return

    mascotas.append({"nombre": nombre, "edad": edad, "peso": peso, "adoptado": False})
    print("Mascota registrada.")


def buscar_mascota(mascotas, nombre):
    for posicion, mascota in enumerate(mascotas):
        if mascota["nombre"] == nombre:
            return posicion
    return -1


def eliminar_mascota(mascotas):
    nombre = input("Nombre de la mascota que deseas eliminar: ")
    posicion = buscar_mascota(mascotas, nombre)
    if posicion == -1:
        print(f"La mascota '{nombre}' no se encuentra registrada.")
    else:
        mascotas.pop(posicion)
        print(f"Se eliminó a {nombre} del registro.")


def actualizar_estado(mascotas):
    for mascota in mascotas:
        mascota["adoptado"] = mascota["peso"] <= 15.0


def mostrar_datos(mascota):
    estado = "ADOPTADO" if mascota["adoptado"] else "EN ADOPCION"
    print(f"Nombre: {mascota['nombre']}")
    print(f"Edad: {mascota['edad']}")
    print(f"Peso: {mascota['peso']}")
    print(f"Estado: {estado}")


def mostrar_mascotas(mascotas):
    actualizar_estado(mascotas)
    print("\n=== LISTA DE MASCOTAS ===")
    if not mascotas:
        print("No hay mascotas registradas.")
    for mascota in mascotas:
        mostrar_datos(mascota)
        print("*" * 40)


def principal():
    mascotas = []
    while True:
        mostrar_menu()
        opcion = leer_opcion()
        match opcion:
            case 1:
                agregar_mascota(mascotas)
            case 2:
                nombre = input("Nombre de la mascota que buscas: ")
                posicion = buscar_mascota(mascotas, nombre)
                if posicion == -1:
                    print(f"La mascota '{nombre}' no se encuentra registrada.")
                else:
                    print(f"Posición en la lista: {posicion}")
                    mostrar_datos(mascotas[posicion])
            case 3:
                eliminar_mascota(mascotas)
            case 4:
                actualizar_estado(mascotas)
                print("Estados actualizados.")
            case 5:
                mostrar_mascotas(mascotas)
            case 6:
                print("Gracias por usar el sistema. Vuelva Pronto")
                break


if __name__ == "__main__":
    principal()
