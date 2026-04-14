hp_heroe = 100
hp_enemigo = 50
def calcular_dano(ataque, defensa):
    dano = ataque - defensa
    if dano < 0:
        return 0
    elif dano >= 0:
        return dano
def aplicar_dano(hp_actual, dano):
    hp_nuevo = hp_actual - dano
    if hp_nuevo < 0:
        return 0
    if hp_nuevo >= 0:
        return hp_nuevo
def mostrar_estado(nombre, hp, hp_max=100):
    print(f"{nombre} HP: {hp}/{hp_max}")
def realizar_ataque(atacante, defensor, dano):
    print(f"{atacante} ataca a {defensor} y le hace {dano} puntos de daño")
mostrar_estado(nombre = "Heroe", hp = 100)
mostrar_estado(nombre = "enemigo", hp = 50)
calcular_dano(ataque=25, defensa=10)
realizar_ataque(atacante = "Heroe", defensor = "Enemigo", dano=15)
aplicar_dano(100,15)
mostrar_estado(nombre= "Enemigo", hp = 35, hp_max =100)
realizar_ataque(atacante = "Heroe", defensor = "Enemigo", dano = 15)
calcular_dano(ataque = 12, defensa = 8)
aplicar_dano(85,15)
mostrar_estado(nombre = "Enemigo", hp = 20, hp_max = 100)