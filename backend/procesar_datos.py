from backend.consultas import cargar_planetas, encontrar_planetas_cercanos
def procesar_planeta(path_archivo, x1, y1, x2, y2, cantidad):
    try:
        generador = cargar_planetas(path_archivo)
        planetas_encontrados = encontrar_planetas_cercanos(
            generador, x1, y1, x2, y2, cantidad)
        return list(planetas_encontrados)
    except FileNotFoundError:
        raise
    except Exception as e:
        print(f"Error al obtener planetas para el mapa: {e}")
        return []