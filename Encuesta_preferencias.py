#Encuesta preferencias 
respuestas_negativas=0 
respuestas_positivas=0 
print("--- Encuesta de preferecias ---") 
edad=1 #Inicializar una variable de control para entrar al bucle. 
while edad > 0: #Bucle principal: se repite mientras la edad sea mayor a cero. 
    edad_valida=False #Validar la edad
    while not edad_valida: #Es el estado inicial necesario para activar el bucle de validación y forzar al usuario a ingresar una respuesta hasta que esta sea correcta.
        edad_input = input("\nDigita tu edad (o 0 para finalizar): ")#Pide la entrada y la guarda como texto
        if edad_input.isdigit(): #Validación si la entrada es un dígito (Solo números) 
            edad= int(edad_input)#Si es un dígito, lo convierte a entero y permite continuar 
            edad_valida=True 
        else:#Si no son dígitos, muestra un error y repite el bucle 
            print("Error: Por favor, ingrese un número válido para la edad.") 
    #Condición de salida: si la edad es 0 o menor, se termina la encuesta 
    if edad <= 0: 
        break #sale del bucle principal 
    #Validadr la respuesta de preferencia 
    respuesta_valida=False 
    while not respuesta_valida: 
        respuesta = input(f"¿Te gusta programar? (sí/no): ").lower().strip()#pedimos la respuesta 
        #comprobar si la respuesta es válida y actualizar el contador 
        if respuesta in ["sí", "si"]: #Aceptación "si" con o sin tilde 
            respuestas_positivas += 1 
            respuesta_valida=True #Rompe el bucle anidado de validación
        elif respuesta == "no": 
            respuestas_negativas += 1 
            respuesta_valida=True #Rompe el bucle anidado de validación
        else: #Mensaje de error si la respuesta no es 'si' ni 'no'
            print("Respuesta incorrecta. Por favor, solo escribe 'si' o 'no'.") 
#Resultados  
print("\n--- Encuesta Finalizada ---") 
print(f"Total de participantes: {respuestas_positivas+respuestas_negativas}") 
print(f"Respuestas positivas: {respuestas_positivas}") 
print(f"Respuestas negativas: {respuestas_negativas}")    