from typing import Generator, List, Tuple
from math import pi
from itertools import groupby, tee, islice
from collections import defaultdict

from utilidades import (
    Astronauta,
    Nave,
    Tripulacion,
    Planeta,
    Mineral,
    PlanetaMineral,
    Mision,
    MisionMineral,
    radio_planeta)

# Cargas 

def cargar_astronautas(path: str) -> Generator[Astronauta, None, None]:
    with open(path,'r',encoding='utf-8') as archivo:
        next(archivo)
        for linea in archivo:
            datos = linea.strip().split(',')
            yield Astronauta(
                id_astronauta = int(datos[0]),
                nombre = datos[1].strip(),
                estado = datos[2].strip(),)

def cargar_naves(path: str) -> Generator[Nave, None, None]:
    with open(path,'r',encoding='utf-8') as archivo:
        next(archivo)
        for linea in archivo:
            datos = linea.strip().split(',')
            yield Nave(
                patente = datos[0].strip(),
                material = datos[1].strip(),
                tamano = datos[2].strip(),
                capacidad_astronautas = int(datos[3]),
                capacidad_minerales = float(datos[4]),
                autonomia = float(datos[5]))

def cargar_tripulaciones(path: str) -> Generator[Tripulacion, None, None]:
    with open(path,'r',encoding='utf-8') as archivo:
        next(archivo)
        for linea in archivo:
            datos = linea.strip().split(',')
            yield Tripulacion(
                id_equipo = int(datos[0]),
                patente_nave = datos[1].strip(),
                id_astronauta = int(datos[2]),
                rango = int(datos[3]))

def cargar_planetas(path: str) -> Generator[Planeta, None, None]:
    with open(path,'r',encoding='utf-8') as archivo:
        next(archivo)
        for linea in archivo:
            datos = linea.strip().split(',')
            yield Planeta(
                id_planeta = int(datos[0]),
                nombre = datos[1].strip(),
                coordenada_x = float(datos[2]),
                coordenada_y = float(datos[3]),
                tamano = datos[4].strip(),
                tipo = datos[5].strip())

def cargar_minerales(path: str) -> Generator[Mineral, None, None]:
    with open(path,'r',encoding='utf-8') as archivo:
        next(archivo)
        for linea in archivo:
            datos = linea.strip().split(',')
            yield Mineral(
                id_mineral = int(datos[0]),
                nombre = datos[1].strip(),
                simbolo_quimico = datos[2].strip(),
                numero_atomico = int(datos[3]),
                masa_atomica = float(datos[4]))

def cargar_planeta_minerales(path: str) -> Generator[PlanetaMineral, None, None]:
    with open(path,'r',encoding='utf-8') as archivo:
        next(archivo)
        for linea in archivo:
            datos = linea.strip().split(',')
            yield PlanetaMineral(
                id_planeta = int(datos[0]),
                id_mineral = int(datos[1]),
                cantidad_disponible = float(datos[2]),
                pureza = float(datos[3]))

def cargar_mision(path: str) -> Generator[Mision, None, None]:
    with open(path,'r',encoding='utf-8') as archivo:
        next(archivo)
        for linea in archivo:
            datos = linea.strip().split(',')
            valor_lograda = datos[5].strip().lower()
            if valor_lograda == 'true':
                lograda = True
            elif valor_lograda == 'false':
                lograda = False
            else:
                lograda = None
            yield Mision(
                id_mision=int(datos[0]),
                fecha=datos[1].strip(),
                hora=datos[2].strip(),
                id_equipo=int(datos[3]),
                id_planeta=int(datos[4]),
                lograda = lograda)

def cargar_materiales_mision(path: str) -> Generator[MisionMineral, None, None]:
    with open(path,'r',encoding='utf-8') as archivo:
        next(archivo)
        for linea in archivo:
            datos = linea.strip().split(',')
            yield MisionMineral(
                id_mision = int(datos[0]),
                id_mineral = int(datos[1]),
                cantidad = float(datos[2]))

# Consultas 1 generador

def naves_de_material(generador_naves: Generator[Nave, None, None], 
                    material: str) -> Generator[Nave, None, None]:
    return filter(lambda nave: nave.material == material, generador_naves)


def misiones_desde_fecha(generador_misiones: Generator[Mision, None, None], fecha: str, 
                        inverso: bool) -> Generator[Mision, None, None]:
    if inverso:
        return filter(lambda mision: mision.fecha <= fecha, 
                generador_misiones)
    else:
        return filter(lambda mision: mision.fecha >= fecha, 
                generador_misiones)


def naves_por_intervalo_carga(generador_naves: Generator[Nave, None, None], 
                            cargas: tuple[float, float]) -> Generator[Nave, None, None]:
    return filter(lambda nave: cargas[0] <= nave.capacidad_minerales <= cargas[1], generador_naves)


def planetas_con_cantidad_de_minerales(generador_planeta_mineral: Generator[PlanetaMineral,
                                        None, None], id_mineral: int, 
                                        cantidad_minima: int) -> List[int]:
    return list(
        pm.id_planeta for pm in generador_planeta_mineral
        if pm.id_mineral == id_mineral 
        and (pm.cantidad_disponible * pm.pureza) >= cantidad_minima)

def naves_astronautas_rango(generador_tripulacion: Generator[Tripulacion, None, None],
                        rango: int, 
                        minimo_astronautas: int) -> Generator[Tuple[str, Generator], None, None]:
    for patente, grupo in groupby(generador_tripulacion, key=lambda t: t.patente_nave):
        ids = list(map(lambda t: t.id_astronauta,filter(lambda t: t.rango >= rango, grupo)))
        if minimo_astronautas < 1 or len(ids) >= minimo_astronautas:
            yield (patente, (id for id in ids))


def cambiar_rango_astronauta(generador_tripulacion: Generator[Tripulacion, None, None],
                            id_astronauta: int, rango_astronauta: 
                            int) -> Generator[Tripulacion, None, None]:
    for tripulacion in generador_tripulacion:
        if tripulacion.id_astronauta == id_astronauta:
            yield tripulacion._replace(rango = rango_astronauta)
        else:
            yield tripulacion
        
def encontrar_planetas_cercanos(generador_planetas: Generator[Planeta, None, None], x1: int, 
                y1: int, x2: int, y2: int,
                cantidad: int | None = None) -> Generator[Planeta, None, None]:
    p = lambda p: (x1 <= p.coordenada_x <= x2) and (y1 <= p.coordenada_y <= y2)
    planetas = filter(p, generador_planetas)
    if cantidad is not None:
        yield from islice(planetas, cantidad)
    else:
        yield from planetas

# Consultas 2 generadores

def disponibilidad_por_planeta(generador_planeta_mineral: Generator[PlanetaMineral, None, None],
                                generador_planetas: Generator[Planeta, None, None], 
                                id_mineral: int) -> Generator[Tuple[str, int, float], None, None]:
    minerales = filter(lambda p: p.id_mineral == id_mineral, generador_planeta_mineral)
    dict_p = {mineral.id_planeta: mineral.cantidad_disponible for mineral in minerales}
    return map(
        lambda p: (p.nombre, p.id_planeta, dict_p.get(p.id_planeta, 0.0)),generador_planetas)

def misiones_por_tipo_planeta(generador_misiones: Generator[Mision, None, None],
                            generador_planetas: Generator[Planeta, None, None], 
                            tipo: str) -> Generator[Mision, None, None]:
    tipo_planetas = filter(lambda p: p.tipo == tipo, generador_planetas)
    ids = set(id.id_planeta for id in tipo_planetas)
    return filter(lambda m: m.id_planeta in ids and m.lograda is not None, generador_misiones)


def naves_pueden_llevar(generador_naves: Generator[Nave, None, None], generador_planeta_mineral:
                        Generator[PlanetaMineral, None, None], id_planeta:
                        int) -> Generator[tuple[str, int, float], None, None]:
    p_minerales = list(map(lambda pm: (pm.id_mineral, pm.cantidad_disponible), 
                filter(lambda pm: pm.id_planeta == id_planeta, generador_planeta_mineral )))
    for nave in generador_naves:
        for id_min, cantidad_disponible in p_minerales:
            cantidad_final = 0.0
            if cantidad_disponible == 0.0:
                if nave.capacidad_minerales > 0:
                    cantidad_final = 100.0
                else:
                    cantidad_final = 0.0
            else:
                porcentaje = (nave.capacidad_minerales * 100) / cantidad_disponible
                cantidad_final = min(porcentaje, 100.0)
            yield (nave.patente, id_min, cantidad_final)


# Consultas 3 generadores

def planetas_por_estadisticas(generador_mineral: Generator[Mineral, None, None], 
                            generador_planeta_mineral: Generator[PlanetaMineral, None, None], 
                            generador_planeta: Generator[Planeta, None, None], 
                            moles_elemento_min: float,
                            concentracion_molar_min: float, 
                            densidad_min: float) -> Generator[Planeta, None, None]:
    dict_masa = {m.id_mineral: m.masa_atomica for m in generador_mineral}
    dict_planeta = {}
    dict_volumen = {}
    for p in generador_planeta:
        dict_planeta[p.id_planeta] = p
        r = radio_planeta(p.id_planeta, p.tamano)
        v = (4 / 3) * pi * (r ** 3)
        dict_volumen[p.id_planeta] = v if v > 0 else 0.0
    planetas_ok = set()
    for pm in generador_planeta_mineral:
        id_p = pm.id_planeta
        id_m = pm.id_mineral
        if id_p in planetas_ok:
            continue
        if id_p not in dict_volumen or id_m not in dict_masa:
            continue  
        v = dict_volumen[id_p]
        masa_atomica = dict_masa[id_m]
        c_g = pm.cantidad_disponible * pm.pureza * 10 ** 6
        densidad = (c_g / v) if v != 0 else 0.0
        moles = (c_g / masa_atomica) if masa_atomica != 0 else 0.0
        concentracion = (moles / v) if v != 0 else 0.0
        cumple = {'c_moles':True, 'c_con':True, 'c_den':True}
        if (moles_elemento_min is not None) and (moles < moles_elemento_min):
            cumple['c_moles'] = False
        if (concentracion_molar_min is not None) and (concentracion < concentracion_molar_min):
            cumple['c_con'] = False   
        if (densidad_min is not None) and (densidad < densidad_min):
            cumple['c_den'] = False
        if cumple['c_moles'] and cumple['c_con'] and cumple['c_den']:
            yield dict_planeta[id_p]
            planetas_ok.add(id_p)


def ganancias_potenciales_por_planeta(generador_minerales: Generator[Mineral, None, None],
                                generador_planeta_mineral: Generator[PlanetaMineral, None, None],
                                generador_planetas: Generator[Planeta, None, None], 
                                precios: dict) -> dict:
    dict_p_id_m = {m.id_mineral: precios.get(m.nombre, 0.0) for m in generador_minerales}
    minerales_por_planeta = defaultdict(list)
    for pm in generador_planeta_mineral:
        minerales_por_planeta[pm.id_planeta].append(pm)
    dict_ganancias = {}
    for planeta in generador_planetas:
        minerales_en_planeta = minerales_por_planeta.get(planeta.id_planeta, [])
        potencial_total = sum((pm.cantidad_disponible * pm.pureza) * 
            dict_p_id_m.get(pm.id_mineral, 0.0) for pm in minerales_en_planeta)
        dict_ganancias[planeta.id_planeta] = potencial_total
    return dict_ganancias

def planetas_visitados_por_nave(generador_planetas: Generator[Planeta, None, None], 
                                generador_misiones: Generator[Mision, None, None], 
                                generador_tripulaciones: Generator[Tripulacion, 
                                None, None]) -> Generator[Tuple[str, str|None, int|None], 
                                                        None, None]:
    dict_planeta = {planeta.id_planeta: planeta.nombre
        for planeta in generador_planetas}
    misiones_x_equipo = defaultdict(list)
    for mision in generador_misiones:
        misiones_x_equipo[mision.id_equipo].append(mision)
    visitas = set()
    patentes_totales = set()
    patentes_visita = set()

    for patente, grupo in groupby(generador_tripulaciones,
                                key=lambda t: t.patente_nave):
        patentes_totales.add(patente)
        try:
            id_equipo = next(grupo).id_equipo
        except StopIteration:
            continue
        lista_de_misiones = misiones_x_equipo.get(id_equipo, [])
        for mision in lista_de_misiones:
            if mision.lograda is not None:
                nombre = dict_planeta.get(mision.id_planeta)
                if nombre:
                    visitas.add((patente, nombre, mision.id_planeta))
                    patentes_visita.add(patente)
    patentes_sin_visita = patentes_totales - patentes_visita
    for visita in visitas:
        yield visita
    for patente in patentes_sin_visita:
        yield (patente, None, None)


def mineral_por_nave(generador_tripulaciones: Generator[Tripulacion, None, None], 
                    generador_misiones: Generator[Mision, None, None], 
                    generador_misiones_mineral: Generator[MisionMineral, 
                    None, None]) -> Generator[Tuple[str, float], None, None]:
    minerales_x_mision = defaultdict(float)
    for mm in generador_misiones_mineral:
        minerales_x_mision[mm.id_mision] += mm.cantidad
    minerales_equipo = defaultdict(float)
    for mision in generador_misiones:
        if mision.lograda is True:
            c_mision = minerales_x_mision.get(mision.id_mision, 0.0)
            minerales_equipo[mision.id_equipo] += c_mision
    equipo_por_nave = {t.patente_nave: t.id_equipo for t in generador_tripulaciones}
    for patente, id_equipo in equipo_por_nave.items():
        cantidad_recolectada = minerales_equipo.get(id_equipo, 0.0)
        yield (patente, cantidad_recolectada)


def porcentaje_extraccion(generador_tripulacion: Generator[Tripulacion, None, None], 
                        generador_mision_mineral: Generator[MisionMineral, None, None], 
                        generador_planeta_mineral: Generator[PlanetaMineral, None, None], 
                        mision : Mision) -> Tuple[float, float]:
    if mision.lograda:
        trip = len(list(filter(lambda t: t.id_equipo == mision.id_equipo, generador_tripulacion)))
        dict_planeta = {}
        for pm in generador_planeta_mineral:
            if pm.id_planeta == mision.id_planeta:
                dict_planeta[pm.id_mineral] = (pm.cantidad_disponible, pm.pureza)
        cantidad_total = 0.0
        cantidad = 0.0
        for mm in generador_mision_mineral:
            if mm.id_mision == mision.id_mision:
                cantidad += mm.cantidad
                if mm.id_mineral in dict_planeta:
                    cant_disp, pureza = dict_planeta[mm.id_mineral]
                    cantidad_total += cant_disp * pureza
        if trip == 0 or cantidad_total == 0:
            return (0.0, 0.0)
        porcen_planeta = (cantidad * 100) / cantidad_total
        porcen_trip = porcen_planeta / trip
        return (porcen_planeta, porcen_trip)
    else:
        return (0.0, 0.0)

# Consultas 4 generadores

def resultado_mision(mision: Mision, generador_naves: Generator[Nave, None, None], 
                     generador_planeta_mineral: Generator[PlanetaMineral, None, None],
                     generador_tripulaciones: Generator[Tripulacion, None, None], 
                     generador_mision_mineral: Generator[MisionMineral, None, None]) -> Mision:
    
    dict_c_naves = {nave.patente: nave.capacidad_minerales for nave in generador_naves}
    patente_asignada = next((trip.patente_nave for trip in generador_tripulaciones
                            if trip.id_equipo == mision.id_equipo), None)
    c_disponible = dict_c_naves.get(patente_asignada, 0.0) if patente_asignada else 0.0
    dict_planeta = {pm.id_mineral: (pm.cantidad_disponible, pm.pureza)
                    for pm in generador_planeta_mineral
                    if pm.id_planeta == mision.id_planeta}
    requerimientos = [mm for mm in generador_mision_mineral if mm.id_mision == mision.id_mision]
    minerales_suficientes = all(
        r.id_mineral in dict_planeta and
        r.cantidad <= dict_planeta[r.id_mineral][0] * dict_planeta[r.id_mineral][1]
        for r in requerimientos)
    carga_total_impura = sum(r.cantidad / dict_planeta[r.id_mineral][1]
        for r in requerimientos
        if r.id_mineral in dict_planeta)
    if minerales_suficientes and carga_total_impura <= c_disponible:
        return mision._replace(lograda=True)
    c_gatochico = next((r.cantidad for r in requerimientos if r.id_mineral == 1), 0.0)
    if (c_gatochico > 0
        and 1 in dict_planeta
        and c_gatochico <= dict_planeta[1][0] * dict_planeta[1][1]
        and c_gatochico / dict_planeta[1][1] <= c_disponible):
        return mision._replace(lograda=True)
    return mision._replace(lograda=False)