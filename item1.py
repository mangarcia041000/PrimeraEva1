# item1.py
# Este script permite registrar dispositivos de red y generar un informe final.

print("Bienvenido al registro de dispositivos de red")
print("Ingrese los dispositivos uno por uno. Para salir, escriba 'Salir', 'S' o 's'.\n")

# Diccionario para almacenar los dispositivos y sus cantidades
dispositivos = {}

# Bucle principal de entrada
while True:
    nombre = input("Nombre del dispositivo: ")
    if nombre.lower() in ['salir', 's']:
        break
    try:
        cantidad = int(input(f"Ingrese la cantidad de '{nombre}': "))
        dispositivos[nombre] = dispositivos.get(nombre, 0) + cantidad
    except ValueError:
        print("⚠️ Por favor ingrese un número válido para la cantidad.")

# Generar informe
print("\n📋 Informe de dispositivos registrados:")
print("--------------------------------------")
total = 0
for nombre, cantidad in dispositivos.items():
    print(f"- {nombre}: {cantidad} unidades")
    total += cantidad

print("--------------------------------------")
print(f"Total de dispositivos registrados: {total}")
print("Gracias por usar el sistema.")