def depositar(cuenta, monto):
    if monto > 0:
        cuenta["saldo"] += monto
        return True
    return False


cuenta_1 = {"titular": "Ana Paula", "saldo": 100}
cuenta_2 = {"titular": "Luis", "saldo": 250}


resultado_1 = depositar(cuenta_1, 50)
resultado_2 = depositar(cuenta_2, -30)

print(f"Depósito en cuenta 1 exitoso: {resultado_1} | Saldo: {cuenta_1['saldo']}")
print(f"Depósito en cuenta 2 exitoso: {resultado_2} | Saldo: {cuenta_2['saldo']}")