# ==========================================
# 📂 DIRECTORIO DE REFERENCIA PYTHON
# ==========================================

# --- 1. SALIDA Y ENTRADA DE DATOS ---
print("Hola mundo")              # Imprimir texto en pantalla
nombre = input("Tu nombre: ")    # Pedir texto al usuario
edad = int(input("Tu edad: "))   # Pedir número (convertir texto a entero)

# --- 2. OPERADORES MATEMÁTICOS ---
suma = 5 + 5
resta = 10 - 2
multiplicacion = 3 * 3
division = 10 / 2        # Resultado con decimales (5.0)
division_entera = 10 // 3 # Resultado sin decimales (3)
modulo = 10 % 3           # Lo que sobra de la división (1)
potencia = 2 ** 3         # 2 elevado a la 3 (8)

# --- 3. OPERADORES DE COMPARACIÓN Y LÓGICOS ---
# Comparadores: == (igual), != (diferente), > (mayor), < (menor), >=, <=
# Lógicos: and (y), or (o), not (no)
x = 10
if x > 5 and x < 20:
    print("El número está entre 5 y 20")

# --- 4. CONDICIONALES (DECISIONES) ---
numero = 10

if numero > 10:
    print("Es mayor a 10")
elif numero == 10:               # ¡Ojo! Doble igual para comparar
    print("Es exactamente 10")
else:
    print("Es menor a 10")

# --- 5. CICLO WHILE (MIENTRAS) ---
contador = 0
while contador < 3:              # Se repite mientras la condición sea Verdadera
    print("Contando:", contador)
    contador = contador + 1      # Importante: avanzar para evitar bucle infinito

# --- 6. SIMULACIÓN DO-WHILE (HACER-MIENTRAS) ---
# Se ejecuta al menos una vez y rompe si se cumple la condición de salida
while True:
    txt = input("Escribe 'salir': ")
    if txt == 'salir':
        break                    # 'break' rompe el ciclo inmediatamente

# --- 7. CICLO FOR (PARA) ---
# Ideal para repetir un número fijo de veces
for i in range(5):               # Del 0 al 4
    print("Repetición:", i)

# --- 8. LISTAS Y TABLAS ---
frutas = ["Manzana", "Pera", "Uva"]  # Lista simple
print(frutas[0])                     # Acceder al primero (Manzana)

# Tabla (Lista de listas)
tabla = [
    ["Juan", 25],
    ["Ana", 30]
]
print(tabla[1][0]) # Fila 1 (Ana), Columna 0 (Nombre) -> Imprime "Ana"

# --- 9. MANEJO DE ERRORES (TRY - EXCEPT) ---
try:
    num = int(input("Dame un número: ")) # Si el usuario pone letras, fallaría aquí
    print("Número válido:", num)
except ValueError:
    print("¡Error! Debes escribir un número, no letras.")

# --- 10. LIBRERÍAS COMUNES ---
import random
azar = random.randint(1, 100) # Número aleatorio entre 1 y 100