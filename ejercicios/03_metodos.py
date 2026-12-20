class CuentaBancaria:
    def __init__(self, titular, saldo_inicial):
        self.titular = titular
        self.saldo = saldo_inicial

    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            return True
        return False

    def retirar(self, monto):
        if monto > 0 and monto <= self.saldo:
            self.saldo -= monto
            return True
        return False

    def consultar_saldo(self):
        return self.saldo


cuenta = CuentaBancaria("Carlos", 500)
print(f"Saldo inicial: {cuenta.consultar_saldo()}")


dep = cuenta.depositar(100)
print(f"depositar(100) -> {dep} | Saldo actual: {cuenta.consultar_saldo()}")


ret_1 = cuenta.retirar(200)
print(f"retirar(200)   -> {ret_1} | Saldo actual: {cuenta.consultar_saldo()}")


ret_2 = cuenta.retirar(600)
if not ret_2:
    print(
        f"Operación rechazada: no se pueden retirar 600 "
        f"(saldo disponible: {cuenta.consultar_saldo()})."
    )
print(f"retirar(600)   -> {ret_2} | Saldo final: {cuenta.consultar_saldo()}")