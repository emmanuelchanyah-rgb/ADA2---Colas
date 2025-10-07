class Cola:
    def __init__(self, nombre, prefijo, ventanilla):
        self.nombre = nombre
        self.prefijo = prefijo 
        self.ventanilla = ventanilla
        self.elementos = []
        self.contador = 0

    def encolar(self):
        self.contador += 1
        turno = f"{self.prefijo}{self.contador}"
        self.elementos.append(turno)
        print(f"\n Cliente agregado a {self.nombre}.\n Turno asignado: {turno}")
        print(f"\n Llamando al turno: {turno}\n")
        print(f" Favor de pasar a la {self.ventanilla}\n")

    def esta_vacia(self):
        return len(self.elementos) == 0

    def mostrar(self):
        if self.esta_vacia():
            return f"{self.nombre}: No hay turnos actuales."
        else:
            turnos = ', '.join(self.elementos)
            return f"{self.nombre}: turnos actuales ({turnos}) - ATENDIDOS"

cola_contratacion = Cola("Cola A - Contratación de seguro", "A", "VENTANILLA 2")
cola_siniestro = Cola("Cola C - Resolución de siniestro", "C", "VENTANILLA 1")

def menu():
    print("-------------------------------")
    print(" BIENVENIDO A SEGUROS PIBI \n")
    print("1. Solicitar un turno")
    print("2. Ver estado de las colas")
    print("3. Salir")

def menu_llegada():
    print("\n¿cual es su caso a atender?")
    print("A. Contratar servicio del seguro ( A )")
    print("B. Resolver un siniestro ( C )")
    opcion = input("Seleccione opción (A/B): ").upper()

    if opcion == "A":
        cola_contratacion.encolar()
    elif opcion == "B":
        cola_siniestro.encolar()
    else:
        print(" Opción no válida. Intente de nuevo.")

while True:
    menu()
    opcion = input("Ingrese opción: ")

    if opcion == "1":
        menu_llegada()
    elif opcion == "2":
        print("\n ESTADO ACTUAL DE LAS COLAS:")
        print(cola_contratacion.mostrar())
        print(cola_siniestro.mostrar())
    elif opcion == "3":
        print("\n Gracias por visitar SEGUROS PIBI. ¡Hasta pronto!")
        break
    else:
        print("Opción inválida. Intente de nuevo.")