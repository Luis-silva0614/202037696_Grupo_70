# ESCENARIO 3: Control de nivel ultrasonico
# Monitoreo y control de bomba

nivel = 10
monitoreo = True
lecturas = 0
max_lecturas = 20

while monitoreo and lecturas < max_lecturas:

    if nivel == 0 or nivel == 100:
        print("ERROR: Falla de lectura del sensor")
        monitoreo = False

    elif nivel < 15:
        print("Control: Bomba encendida - Nivel bajo")
        nivel += 5

    elif nivel >= 15 and nivel <= 85:
        print("Control: Operacion hidraulica normal")
        nivel += 2

    else:
        print("Control: Bomba apagada - Tanque lleno")
        nivel -= 4

    lecturas += 1

print("Monitoreo finalizado.")
print("Nivel final:", nivel, "%")
print("Lecturas realizadas:", lecturas)
