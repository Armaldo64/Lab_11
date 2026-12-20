# Una Clase es el molde que define qué atributos y comportamientos tendrán los objetos, y no guarda datos concretos por sí misma.
# Una Instancia es cada modelo creado a partir de esa clase, con sus propios valores independientes.

class CuentaBancaria:
    def __init__(self, titular, saldo):
        # self hace referencia a la instancia específica que se está creando o manipulando en ese momento.
        # Permite que cada objeto almacene sus propios atributos sin sobrescribir los de otras instancias.
        self.titular = titular
        self.saldo = saldo


cuenta_1 = CuentaBancaria("María", 300)
cuenta_2 = CuentaBancaria("Carlos", 800)

print("Estado inicial:")
print(f"Cuenta 1 -> Titular: {cuenta_1.titular}, Saldo: {cuenta_1.saldo}")
print(f"Cuenta 2 -> Titular: {cuenta_2.titular}, Saldo: {cuenta_2.saldo}")


cuenta_1.saldo = 450.0

print("\nDespués de modificar solo cuenta_1:")
print(f"Cuenta 1 -> Titular: {cuenta_1.titular}, Saldo: {cuenta_1.saldo}")
print(f"Cuenta 2 -> Titular: {cuenta_2.titular}, Saldo: {cuenta_2.saldo}")