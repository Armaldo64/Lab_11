class Persona:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad if edad >= 0 else 0
        self.carrera = carrera

    def es_mayor_de_edad(self):
        return self.edad >= 18


def persona_mayor_edad(lista_personas):
    """Devuelve el objeto Persona con mayor edad, o None si la lista está vacía."""
    if not lista_personas:
        return None

    mayor = lista_personas[0]
    for persona in lista_personas[1:]:
        if persona.edad > mayor.edad:
            mayor = persona
    return mayor


personas = [
    Persona("Ana", 19, "Ingeniería"),
    Persona("Luis", 17, "Comunicación"),
    Persona("Sofía", 22, "Ingeniería"),
    Persona("Carlos", 18, "Derecho"),
]

carrera_objetivo = "Ingeniería"
mayores_de_edad = 0
filtradas_por_carrera = []
suma_edades = 0

print("Nombres registrados:")
for p in personas:
    print(f"- {p.nombre}")
    suma_edades += p.edad
    if p.es_mayor_de_edad():
        mayores_de_edad += 1
    if p.carrera == carrera_objetivo:
        filtradas_por_carrera.append(p)


if len(personas) > 0:
    promedio_edad = suma_edades / len(personas)
else:
    promedio_edad = 0.0

print(f"\nCantidad de mayores de edad: {mayores_de_edad}")
print(f"Estudiantes de {carrera_objetivo}: {[p.nombre for p in filtradas_por_carrera]}")
print(f"Promedio de edad: {promedio_edad:.2f}")


mayor = persona_mayor_edad(personas)
if mayor is not None:
    print(f"Persona de mayor edad: {mayor.nombre} ({mayor.edad} años)")