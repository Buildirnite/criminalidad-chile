import pandas as pd
import numpy as np
import os

def generar_datos_criminalidad():
    # Asegurar que el directorio data existe
    os.makedirs('data', exist_ok=True)

    anos = list(range(2018, 2026))

    regiones = [
        'Arica y Parinacota', 'Tarapacá', 'Antofagasta', 'Atacama', 'Coquimbo',
        'Valparaíso', 'Metropolitana de Santiago', 'Libertador Gral. Bernardo O\'Higgins',
        'Maule', 'Ñuble', 'Biobío', 'La Araucanía', 'Los Ríos', 'Los Lagos',
        'Aysén del Gral. Carlos Ibáñez del Campo', 'Magallanes y de la Antártica Chilena'
    ]

    # Pesos poblacionales aproximados para hacer los datos realistas
    pesos_regiones = {
        'Arica y Parinacota': 0.013, 'Tarapacá': 0.02, 'Antofagasta': 0.035,
        'Atacama': 0.016, 'Coquimbo': 0.043, 'Valparaíso': 0.1,
        'Metropolitana de Santiago': 0.4, 'Libertador Gral. Bernardo O\'Higgins': 0.05,
        'Maule': 0.055, 'Ñuble': 0.026, 'Biobío': 0.08, 'La Araucanía': 0.05,
        'Los Ríos': 0.02, 'Los Lagos': 0.045,
        'Aysén del Gral. Carlos Ibáñez del Campo': 0.005, 'Magallanes y de la Antártica Chilena': 0.009
    }

    delitos = [
        'Robo con violencia', 'Robo por sorpresa', 'Hurto', 'Lesiones',
        'Violencia intrafamiliar', 'Delitos sexuales', 'Homicidio', 'Robo de vehículo'
    ]

    # Pesos por tipo de delito (Hurto y VIF suelen ser más altos, Homicidio mucho menor)
    pesos_delitos = {
        'Robo con violencia': 0.12, 'Robo por sorpresa': 0.15, 'Hurto': 0.25,
        'Lesiones': 0.15, 'Violencia intrafamiliar': 0.18, 'Delitos sexuales': 0.03,
        'Homicidio': 0.002, 'Robo de vehículo': 0.118
    }

    # Base total de casos anuales a nivel nacional (aprox 400.000 a 500.000)
    base_casos = 450000

    datos = []

    # Semilla para resultados reproducibles
    np.random.seed(42)

    for anio in anos:
        # Tendencia suave para años recientes, más variable para años anteriores
        if anio >= 2024:
            factor_tendencia = 1 + np.random.uniform(-0.02, 0.02)
        else:
            factor_tendencia = 1 + np.random.uniform(-0.05, 0.08)
        casos_anio = int(base_casos * factor_tendencia)

        for region in regiones:
            for delito in delitos:
                # Calcular casos base usando los pesos
                casos_esperados = casos_anio * pesos_regiones[region] * pesos_delitos[delito]

                # Añadir algo de ruido aleatorio para que no sea perfectamente proporcional
                ruido = np.random.normal(1, 0.1)
                casos_finales = max(0, int(casos_esperados * ruido))

                datos.append({
                    'anio': anio,
                    'region': region,
                    'tipo_delito': delito,
                    'casos': casos_finales
                })

    df = pd.DataFrame(datos)

    # Guardar CSV
    ruta_csv = 'data/criminalidad_chile.csv'
    df.to_csv(ruta_csv, index=False)
    print(f"Datos generados exitosamente en: {ruta_csv}")
    print(f"Total de filas: {len(df)}")

if __name__ == '__main__':
    generar_datos_criminalidad()
