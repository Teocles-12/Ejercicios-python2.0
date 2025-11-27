#  Investigación sobre Bucles (Estructuras Repetitivas)

Los bucles o ciclos son una herramienta fundamental en programación que permiten ejecutar un bloque de código repetidamente, evitando tener que escribir la misma instrucción muchas veces.

---

## 1. Diferencias entre Bucles Controlados por Contador y por Condición

La principal diferencia radica en si **conocemos de antemano** cuántas veces se ejecutará el ciclo.

| Característica | Bucle Controlado por **Contador** (típicamente `for`) | Bucle Controlado por **Condición** (típicamente `while`) |
| :--- | :--- | :--- |
| **Cantidad de Iteraciones** | **Definida y conocida** de antemano (ej: 10 veces). | **Indefinida o desconocida**. Depende de una condición que puede cambiar. |
| **Propósito Principal** | Iterar sobre una secuencia (lista, cadena, rango de números). | Repetir un proceso hasta que se cumpla o deje de cumplirse una condición lógica. |
| **Mecanismo de Parada** | Se detiene automáticamente cuando el contador llega a su límite o se recorre toda la secuencia. | Se detiene cuando la **condición booleana** se evalúa como `False`. |

### Ejemplos Cotidianos

| Tipo de Bucle | Ejemplo Cotidiano | Explicación |
| :--- | :--- | :--- |
| **Contador** (`for`) | **Pagar la cuota de un préstamo** a 12 meses. | La acción (pagar) se repite un número *fijo* de veces (12). |
| **Condición** (`while`) | **Hervir agua en una estufa** hasta que alcance 100°C. | La acción (esperar) se repite *mientras* la condición (`temperatura < 100°C`) sea verdadera. No sabes cuántos minutos tardará. |

---

## 2. ¿Cuándo es más apropiado usar `while` en lugar de `for`?

En Python, el bucle **`for`** está optimizado para **iterar sobre colecciones** (listas, tuplas, diccionarios) o un rango fijo de números.

Se debe usar **`while`** en lugar de **`for`** cuando:

1.  **El número de repeticiones es indeterminado:** Se desconoce cuántas veces se necesitará repetir el código hasta que la condición de parada se cumpla (ej: validar una contraseña, leer datos de un sensor, esperar la entrada del usuario).
2.  **Se necesita validar una entrada:** Es ideal para el *patrón centinela* (como en tu ejercicio), donde el bucle se ejecuta hasta que el usuario ingresa un valor especial (el centinela, como el `0` para finalizar la encuesta).
3.  **Se modifica la colección durante la iteración:** Usar `for` mientras se añaden o eliminan elementos de una lista puede causar errores. `while` da un control más explícito sobre la lógica de modificación.

---

## 3. Bucle Infinito (Infinite Loop)

### ¿Qué es un Bucle Infinito?

Un **bucle infinito** es una secuencia de instrucciones dentro de un ciclo que **nunca termina de ejecutarse** porque la condición que controla el bucle nunca llega a ser `False`.

**Ejemplo Lógico Común:**
```python
contador = 1
while contador < 5:
    print(contador)
    # ¡ERROR LÓGICO! Falta la línea contador += 1 
En este caso, contador siempre es 1, por lo tanto contador < 5 siempre es True, y el programa imprime 1 sin cesar. 

CÓMO PREVENIRLO Y DETECTRLO 
Prevenir: Asegurarse de que exista una línea de código dentro del bucle que modifique la variable de control para que la condición se vuelva False eventualmente.  

Dectección durante la ejecución: El programa se queda congelado o no responde al intentar detenerlo (en entornos de desarrollo como IDLE o PyCharm).  

Prevenir (Alternativa): En bucles while True (intencionalmente infinitos), asegurarse de incluir una sentencia break basada en una condición interna. 

Dectección durante la ejecución: Consume el 100% de la CPU del sistema, y la salida en la consola se repite sin control.

Sentencias break y continue

Estas sentencias se utilizan para modificar el flujo de control dentro de un ciclo (for o while).

break

    Función: Termina el ciclo completamente e inmediatamente.

    Comportamiento: El control del programa salta a la primera línea de código que se encuentra después del bucle.

    Uso: Detener la iteración cuando se encuentra el resultado deseado o cuando ocurre un error grave.

continue

    Función: Detiene la iteración actual y salta a la siguiente iteración.

    Comportamiento: El código que sigue a continue dentro del bucle para esa iteración específica se omite. En un bucle while, salta de nuevo a verificar la condición.

    Uso: Omitir elementos que no cumplen un criterio específico sin salir del bucle. Por ejemplo, saltar los números pares e imprimir solo los impares. 

    El Error Lógico más Común al usar while

El error lógico más frecuente al usar el bucle while es el olvido de actualizar la variable de control, lo que lleva directamente a un bucle infinito (como se explicó en la sección 3).

¿Cómo Evitarlo?

    Inicialización: Asegúrate de que la variable que se usa en la condición (while) esté inicializada con un valor antes del bucle.

    Actualización: El cuerpo del bucle debe contener una línea de código que cambie el valor de la variable de control, acercándola a la condición de salida.

Ejemplo de cómo evitarlo (Actualización de la Variable): 
# 1. Inicialización (antes del bucle)
intento = 0 
contrasena_correcta = "1234"

while intento < 3: # Condición
    # 2. Código del bucle...
    clave_ingresada = input("Ingrese clave: ") 
    if clave_ingresada == contrasena_correcta:
        print("Acceso concedido.")
        break # Salida anticipada si tiene éxito
    
    # 3. ¡Actualización crucial! (dentro del bucle)
    intento += 1 

print("El programa ha finalizado.")
