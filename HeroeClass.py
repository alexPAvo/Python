# 1. Definimos el MOLDE (Clase)
class Heroe:
    # 2. El CONSTRUCTOR (La función que configura al héroe cuando nace)
    # self siempre va primero. Luego lo que necesitas para crearlo.
    def __init__(self, nombre_que_le_doy, salud_inicial):
        
        # 3. GUARDAR LOS DATOS (Atributos)
        # Aquí tomamos lo que nos dieron y lo pegamos al cuerpo del héroe (self)
        self.nombre = nombre_que_le_doy
        self.salud = salud_inicial

# --- Fuera de la clase ---

# 4. CREAR EL OBJETO (Instanciar)
# Usamos el nombre de la clase como si fuera una función
mi_personaje = Heroe("Batman", 100)

print(mi_personaje.nombre) # Imprime: Batman
print(mi_personaje.salud) # Imprime: salud