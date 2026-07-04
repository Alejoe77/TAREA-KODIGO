#Danilo Linares

import os
import re
from datetime import datetime

def seleccionar_archivo():
    """Permite al usuario ingresar la ruta del archivo y valida su existencia."""
    while True:
        ruta = input("Introduce la ruta del archivo de logs a analizar (o 'salir'): ").strip()
        if ruta.lower() == 'salir':
            return None
        if os.path.exists(ruta) and os.path.isfile(ruta):
            return ruta
        print(f"❌ Error: El archivo en '{ruta}' no existe. Inténtalo de nuevo.\n")

def analizar_logs(ruta_archivo):
    """
    Analiza el archivo de logs línea por línea.
    
    Decision mia:
    - Se usa una expresión regular para separar el nivel, la fecha y el mensaje.
    - Si la línea no coincide con el patrón exacto o la fecha es inválida, 
      se cuenta como 'malformada' pero NO se detiene la ejecución del programa (tolerancia a fallos).
    """
    # Resumen de contadores
    resumen = {
        "TOTAL_EVENTOS": 0,
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0,
        "MALFORMADAS": 0
    }
    
    # Expresión regular sugerida por la IA para capturar: [NIVEL] AAAA-MM-DD Mensaje
    patron = r'^\[(INFO|WARNING|ERROR)\]\s+(\d{4}-\d{2}-\d{2})\s+(.+)$'
    
    print(f"\n--- Iniciando análisis de: {ruta_archivo} ---\n")
    
    with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
        for num_linea, linea in enumerate(archivo, start=1):
            linea = linea.strip()
            if not linea:
                continue  # Ignorar líneas vacías por completo
            
            resumen["TOTAL_EVENTOS"] += 1
            match = re.match(patron, linea)
            
            if match:
                nivel, fecha_str, mensaje = match.groups()
                
                # Decision mia: Validación estricta de fecha
                # La IA sugirió que el regex bastaba, pero el estudiante decidió validar con datetime
                # para evitar fechas imposibles como 2025-02-31.
                try:
                    datetime.strptime(fecha_str, "%Y-%m-%d")
                    # Si es válida, sumamos al tipo de severidad correspondiente
                    resumen[nivel] += 1
                except ValueError:
                    print(f"⚠️ Alerta [Línea {num_linea}]: Fecha inválida lógica '{fecha_str}'.")
                    resumen["MALFORMADAS"] += 1
            else:
                # Decision mia: Qué hacer si falta información
                # Se decide notificar la línea incompleta en consola y sumarla a malformadas.
                print(f"⚠️ Alerta [Línea {num_linea}]: Estructura incorrecta o incompleta -> '{linea}'")
                resumen["MALFORMADAS"] += 1

    return resumen

def mostrar_resumen(resumen):
    """Muestra los resultados formateados en la consola."""
    print("\n" + "="*40)
    print("        RESUMEN DEL ANÁLISIS DE LOGS        ")
    print("="*40)
    print(f" Total de líneas evaluadas: {resumen['TOTAL_EVENTOS']}")
    print("-"*40)
    print(f" 🟢 Eventos [INFO]:    {resumen['INFO']}")
    print(f" 🟡 Eventos [WARNING]: {resumen['WARNING']}")
    print(f" 🔴 Eventos [ERROR]:   {resumen['ERROR']}")
    print("-"*40)
    print(f" ❌ Líneas malformadas/incompletas: {resumen['MALFORMADAS']}")
    print("="*40 + "\n")

if __name__ == "__main__":
    print("=== Bienvenido al Analizador de Logs Inteligente Creador por Danilo Linares ===")
    archivo_elegido = seleccionar_archivo()
    if archivo_elegido:
        resultados = analizar_logs(archivo_elegido)
        mostrar_resumen(resultados)
    print("Programa finalizado. ¡Hasta luego Coach Ronald Mejia!")