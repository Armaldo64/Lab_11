class Persona:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        if edad < 0:
            print(f"Aviso: edad inválida ({edad}) para {nombre}. Se asigna 0.")
            self.edad = 0
        else:
            self.edad = edad
        self.carrera = carrera

    def presentarse(self):
        return f"Hola, soy {self.nombre}, tengo {self.edad} años y estudio {self.carrera}."

    def cumplir_anios(self):
        self.edad += 1

    def es_mayor_de_edad(self):
        return self.edad >= 18


persona_1 = Persona("Valeria", 17, "Ingeniería en Sistemas")
persona_2 = Persona("Diego", 20, "Comunicación Social")

print(persona_1.presentarse())
print(persona_2.presentarse())


print(f"\nAntes de cumplir años -> Edad: {persona_1.edad} | ¿Mayor de edad?: {persona_1.es_mayor_de_edad()}")
persona_1.cumplir_anios()
print(f"Después de cumplir años -> Edad: {persona_1.edad} | ¿Mayor de edad?: {persona_1.es_mayor_de_edad()}")


persona_invalida = Persona("Prueba", -5, "Derecho")
print(persona_invalida.presentarse())