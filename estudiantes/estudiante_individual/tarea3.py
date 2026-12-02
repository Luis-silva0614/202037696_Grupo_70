# TAREA 3: Consulta de registros del sensor BME680

mapa_bme680 = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

# Control del numero de consultas
max_consultas = 5
contador = 0

print("===================================")
print(" CONSULTA DE REGISTROS DEL BME680")
print("===================================")

while contador < max_consultas:

    direccion = input(
        "\nIngrese una direccion (0x60, 0x61, 0x62) "
        "o escriba SALIR: "
    ).strip().lower()

    if direccion == "salir":
        print("Programa finalizado por el usuario.")
        break

    # Acceso seguro al registro
    registro = mapa_bme680.get(direccion)

    if registro is not None:
        print("\nRegistro encontrado:", direccion)
        print("Especificaciones:")

        for clave, valor in registro.items():
            print(f"  {clave}: {valor}")

        # Consulta opcional de un parametro
        parametro = input(
            "\nIngrese un parametro (status, calib_val, limit): "
        ).strip()

        valor = registro.get(parametro)

        if parametro in registro:
            print(f"Resultado: {parametro} = {valor}")
        else:
            print("Error controlado: parametro no encontrado.")

    else:
        print("Error controlado: direccion no encontrada.")

    contador += 1

    print(f"\nConsultas realizadas: {contador}/{max_consultas}")

print("\nFin del programa.")
