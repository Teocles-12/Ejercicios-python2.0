#Variables de estado 
es_de_noche=True #Simula si es de noche. (True para permitir encender luces)
temperatura=16 #Simula la temperatura ambiente actual
luces_encendidas=False 
calefaccion_activa=False 
def mostrar_estado(): 
    """Imprime el estado actual de la vivienda.""" 
    print("\n--- Estado Actual ---") 
    print(f"Temperatura exterior: {temperatura}°C") 
    print(f"Momento del día: {'Noche' if es_de_noche else 'Día'}") 
    print(f"Luces: {'Encendidas' if luces_encendidas else 'Apagadas'}") 
    print(f"Calefacción: {'Activa' if calefaccion_activa else 'Inactiva'}") 
    print("---------------------------------------\n") 
    
#Bucle principal del menú 
while True: 
    mostrar_estado() 
    print("--- Panel de control doméstico ---") 
    print("1. Encender/Apagar luces") 
    print("2. Activar/Desactivar calefacción") 
    print("3. Cambiar el momento del día (Simulación)") 
    print("4. Salir del sistema") 
    
    opcion= input("Seleccione una opción (1-4): ").strip() 
    #Control de luces 
    if opcion == "1": 
        if not luces_encendidas: #Condición de validación: Las luces solo pueden encenderse de noche
            if es_de_noche: 
                luces_encendidas: True 
                print("Luces encendidas con éxito.") 
            else: 
                print("Error: Las luces solo pueden encenderse si es de noche.") 
        else: 
            luces_encendidas=False #Al apagar las luces, se verifica si la calefacción debe apagarse 
            if calefaccion_activa: 
                calefaccion_activa=False 
                print("Luces apagadas. La calefacción se desactivó automáticamente.") 
            print("Luces apagadas.") 
    elif opcion == "2": #Control de calefacción 
        if not calefaccion_activa: 
            if temperatura < 18: #Condición 2: temperatura menor a 18°C 
                if luces_encendidas: 
                    calefaccion_activa=True 
                    print("Calefacción activada con éxito.") 
                else: 
                    print("Error: La calefacción requiere que las luces estén encendidas.") 
            else: 
                print(f"Error: La temperatura ({temperatura}°C) es demasiado alta para encender la calefacción.") 
        else: 
            calefaccion_activa=False 
            print("Calefacción desactivada.") 
    #Simular cambio de día/noche 
    elif opcion == "3": 
        es_de_noche = not es_de_noche 
        if not es_de_noche and luces_encendidas: #Si se hace de día las luces se apagan automáticamnete. 
            luces_encendidas=False 
            if calefaccion_activa:  
                calefaccion_activa=False
                print("Se hizo de día. Luces y calefacción desactivadas automáticamente.") 
            else: 
                print("Se hizo de día. Luces desactivadas automáticamente.") 
        elif es_de_noche: 
            print("Se ha simulado el cambio a la noche.") 
        else: 
            print("Se ha simulado el cambio al día.") 
    #Salir 
    elif opcion == "4": 
        print("Saliendo del panel de control.") 
        break 
    else: 
        print("Opción no válida. Por favor, selecciona 1, 2, 3 o 4.")
        
              