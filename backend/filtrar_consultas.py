from backend.consultas import (
                cargar_astronautas, cargar_naves, cargar_tripulaciones,
                cargar_planetas, cargar_minerales, cargar_planeta_minerales,
                cargar_mision, cargar_materiales_mision
            )
def filtrar(path_archivo, texto_consulta):
    dict_verificar = {}
    parte = texto_consulta.split(',')
    entidad = parte[0].strip()
    for i in range(1, len(parte)):
        if '=' in parte[i]:
            clave, valor = parte[i].split('=', 1)
            dict_verificar[clave.strip()] = valor.strip()
    resultados = []
    if entidad.title() == 'Astronauta' or entidad.title() == 'Astronautas':
        generador = cargar_astronautas(path_archivo)
        for i in generador:
            cumple = True
            if 'id_astronauta' in dict_verificar:
                if str(i.id_astronauta) != dict_verificar['id_astronauta']:
                    cumple = False
            if 'nombre' in dict_verificar:
                if i.nombre != dict_verificar['nombre']:
                    cumple = False
            if 'estado' in dict_verificar:
                if i.estado != dict_verificar['estado']:
                    cumple = False
            if cumple:
                resultados.append(i)
    elif entidad.title() == 'Nave' or entidad.title() == 'Naves':
        generador = cargar_naves(path_archivo)
        for i in generador:
            cumple = True
            if 'patente' in dict_verificar:
                if i.patente != dict_verificar['patente']:
                    cumple = False
            if 'material' in dict_verificar:
                if i.material != dict_verificar['material']:
                    cumple = False
            if 'tamano' in dict_verificar:
                if i.tamano != dict_verificar['tamano']:
                    cumple = False
            if 'capacidad_astronautas' in dict_verificar:
                if str(i.capacidad_astronautas) != dict_verificar['capacidad_astronautas']:
                    cumple = False
            if 'capacidad_minerales' in dict_verificar:
                if str(i.capacidad_minerales) != dict_verificar['capacidad_minerales']:
                    cumple = False
            if 'autonomia' in dict_verificar:
                if str(i.autonomia) != dict_verificar['autonomia']:
                    cumple = False
            if cumple:
                resultados.append(i)
    elif entidad.title() == 'Tripulacion' or entidad.title() == 'Tripulaciones':
        generador = cargar_tripulaciones(path_archivo)
        for i in generador:
            cumple = True
            if 'id_equipo' in dict_verificar:
                if str(i.id_equipo) != dict_verificar['id_equipo']:
                    cumple = False
            if 'patente_nave' in dict_verificar:
                if i.patente_nave != dict_verificar['patente_nave']:
                    cumple = False
            if 'id_astronauta' in dict_verificar:
                if str(i.id_astronauta) != dict_verificar['id_astronauta']:
                    cumple = False
            if 'rango' in dict_verificar:
                if str(i.rango) != dict_verificar['rango']:
                    cumple = False
            if cumple:
                resultados.append(i)
    elif entidad.title() == 'Planeta' or entidad.title() == 'Planetas':
        generador = cargar_planetas(path_archivo)
        for i in generador:
            cumple = True
            if 'id_planeta' in dict_verificar:
                if str(i.id_planeta) != dict_verificar['id_planeta']:
                    cumple = False
            if 'nombre' in dict_verificar:
                if i.nombre != dict_verificar['nombre']:
                    cumple = False
            if 'coordenada_x' in dict_verificar:
                if str(i.coordenada_x) != dict_verificar['coordenada_x']:
                    cumple = False
            if 'coordenada_y' in dict_verificar:
                if str(i.coordenada_y) != dict_verificar['coordenada_y']:
                    cumple = False
            if 'tamano' in dict_verificar:
                if i.tamano != dict_verificar['tamano']:
                    cumple = False
            if 'tipo' in dict_verificar:
                if i.tipo != dict_verificar['tipo']:
                    cumple = False
            if cumple:
                resultados.append(i)
    elif entidad.title() == 'Mineral' or entidad.title() == 'Minerales':
        generador = cargar_minerales(path_archivo)
        for i in generador:
            cumple = True
            if 'id_mineral' in dict_verificar:
                if str(i.id_mineral) != dict_verificar['id_mineral']:
                    cumple = False
            if 'nombre' in dict_verificar:
                if i.nombre != dict_verificar['nombre']:
                    cumple = False
            if 'simbolo_quimico' in dict_verificar:
                if i.simbolo_quimico != dict_verificar['simbolo_quimico']:
                    cumple = False
            if 'numero_atomico' in dict_verificar:
                if str(i.numero_atomico) != dict_verificar['numero_atomico']:
                    cumple = False
            if 'masa_atomica' in dict_verificar:
                if str(i.masa_atomica) != dict_verificar['masa_atomica']:
                    cumple = False
            if cumple:
                resultados.append(i)
    elif entidad.lower() in ['planetamineral','planeta mineral']:
        generador = cargar_planeta_minerales(path_archivo)
        for i in generador:
            cumple = True
            if 'id_planeta' in dict_verificar:
                if str(i.id_planeta) != dict_verificar['id_planeta']:
                    cumple = False
            if 'id_mineral' in dict_verificar:
                if str(i.id_mineral) != dict_verificar['id_mineral']:
                    cumple = False
            if 'cantidad_disponible' in dict_verificar:
                if str(i.cantidad_disponible) != dict_verificar['cantidad_disponible']:
                    cumple = False
            if 'pureza' in dict_verificar:
                if str(i.pureza) != dict_verificar['pureza']:
                    cumple = False
            if cumple:
                resultados.append(i)
    elif entidad.title() == 'Mision' or entidad.title() == 'Misiones':
        generador = cargar_mision(path_archivo)
        for i in generador:
            cumple = True
            if 'id_mision' in dict_verificar:
                if str(i.id_mision) != dict_verificar['id_mision']:
                    cumple = False
            if 'fecha' in dict_verificar:
                if i.fecha != dict_verificar['fecha']:
                    cumple = False
            if 'hora' in dict_verificar:
                if i.hora != dict_verificar['hora']:
                    cumple = False
            if 'id_equipo' in dict_verificar:
                if str(i.id_equipo) != dict_verificar['id_equipo']:
                    cumple = False
            if 'id_planeta' in dict_verificar:
                if str(i.id_planeta) != dict_verificar['id_planeta']:
                    cumple = False
            if 'lograda' in dict_verificar:
                if str(i.lograda) != dict_verificar['lograda']:
                    cumple = False
            if cumple:
                resultados.append(i)
    elif entidad.lower() in ['misionmineral','mision mineral']:
        generador = cargar_materiales_mision(path_archivo)
        for i in generador:
            cumple = True
            if 'id_mision' in dict_verificar:
                if str(i.id_mision) != dict_verificar['id_mision']:
                    cumple = False
            if 'id_mineral' in dict_verificar:
                if str(i.id_mineral) != dict_verificar['id_mineral']:
                    cumple = False
            if 'cantidad' in dict_verificar:
                if str(i.cantidad) != dict_verificar['cantidad']:
                    cumple = False
            if cumple:
                resultados.append(i)
    else:
        raise ValueError(f'"{entidad}" no es valida')
    return resultados