import random
import datetime
def generar_nombre():
    nombre = ["Juan","Pepe","Miguel","Emiliana","Maria"]
    p = random.choice(nombre)
    return p
nom = generar_nombre()
nom_2 = generar_nombre()
nom_3 = generar_nombre()
def generar_clase():
    clase = ["Guerrero","Clerigo","Hechicero","Asesino"]
    c = random.choice(clase)
    return c
cl = generar_clase()
cl_2 = generar_clase()
cl_3 = generar_clase()
def generar_hp():
    hp = random.randint(80, 120)
    return hp
ht = generar_hp()
ht_2 = generar_hp()
ht_3 = generar_hp()
def mostrar_fecha():
    fecha = datetime.datetime.now()
    return fecha
p = mostrar_fecha()
print("=== GENERADOR DE AVENTURAS ===")
print(f"Fecha: {p}")

print("=== Héroes Generados ===")
print(f"Héroe 1: {nom} | Clase: {cl}, HP: {ht}")
print(f"Héroe 2: {nom_2} | Clase: {cl_2}, HP: {ht_2}")
print(f"Héroe 3: {nom_3} | Clase: {cl_3}, HP: {ht_3}")
