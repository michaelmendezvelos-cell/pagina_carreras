"""
pagina.py

Script en Python que genera una página HTML detallada sobre las estadísticas de carreras estudiadas en los últimos años.
La página incluye análisis de matriculación, graduación, deserción y tendencias por carrera, género y área académica.
"""

from datetime import datetime
from pathlib import Path

# Datos estructurados de carreras y estadísticas de los últimos años.
AÑOS = [2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026, 2024, 2025, 2026]
CARRERAS = [
    "Ingeniería", "Medicina", "Derecho", "Economía", "Psicología",
    "Arquitectura", "Educación", "Ciencias de la Computación", "Biología", "Administración"
]

DATOS_CARRERAS = {
    2019: {
        "Ingeniería": {"matriculados": 28400, "graduados": 5400, "abandono": 0.22, "solicitudes": 52000},
        "Medicina": {"matriculados": 19700, "graduados": 3100, "abandono": 0.12, "solicitudes": 30500},
        "Derecho": {"matriculados": 23200, "graduados": 4200, "abandono": 0.18, "solicitudes": 45000},
        "Economía": {"matriculados": 19800, "graduados": 3600, "abandono": 0.20, "solicitudes": 39000},
        "Psicología": {"matriculados": 24800, "graduados": 4700, "abandono": 0.17, "solicitudes": 47000},
        "Arquitectura": {"matriculados": 13500, "graduados": 2500, "abandono": 0.24, "solicitudes": 22000},
        "Educación": {"matriculados": 21100, "graduados": 5500, "abandono": 0.19, "solicitudes": 38000},
        "Ciencias de la Computación": {"matriculados": 21900, "graduados": 4800, "abandono": 0.16, "solicitudes": 44000},
        "Biología": {"matriculados": 14500, "graduados": 2800, "abandono": 0.21, "solicitudes": 24000},
        "Administración": {"matriculados": 25500, "graduados": 5200, "abandono": 0.18, "solicitudes": 51000},
    },
    2020: {
        "Ingeniería": {"matriculados": 29200, "graduados": 5600, "abandono": 0.23, "solicitudes": 53500},
        "Medicina": {"matriculados": 20300, "graduados": 3300, "abandono": 0.13, "solicitudes": 31800},
        "Derecho": {"matriculados": 23800, "graduados": 4300, "abandono": 0.19, "solicitudes": 46200},
        "Economía": {"matriculados": 20600, "graduados": 3700, "abandono": 0.21, "solicitudes": 40200},
        "Psicología": {"matriculados": 25400, "graduados": 4900, "abandono": 0.18, "solicitudes": 48300},
        "Arquitectura": {"matriculados": 14000, "graduados": 2600, "abandono": 0.25, "solicitudes": 22700},
        "Educación": {"matriculados": 21700, "graduados": 5700, "abandono": 0.20, "solicitudes": 39100},
        "Ciencias de la Computación": {"matriculados": 22800, "graduados": 5000, "abandono": 0.17, "solicitudes": 45500},
        "Biología": {"matriculados": 14800, "graduados": 2900, "abandono": 0.22, "solicitudes": 25000},
        "Administración": {"matriculados": 26300, "graduados": 5400, "abandono": 0.19, "solicitudes": 52400},
    },
    2021: {
        "Ingeniería": {"matriculados": 30100, "graduados": 5900, "abandono": 0.20, "solicitudes": 54800},
        "Medicina": {"matriculados": 21200, "graduados": 3450, "abandono": 0.11, "solicitudes": 33000},
        "Derecho": {"matriculados": 24700, "graduados": 4500, "abandono": 0.18, "solicitudes": 47800},
        "Economía": {"matriculados": 21500, "graduados": 3850, "abandono": 0.19, "solicitudes": 41700},
        "Psicología": {"matriculados": 26100, "graduados": 5100, "abandono": 0.16, "solicitudes": 49700},
        "Arquitectura": {"matriculados": 14500, "graduados": 2650, "abandono": 0.22, "solicitudes": 23500},
        "Educación": {"matriculados": 22400, "graduados": 6000, "abandono": 0.18, "solicitudes": 40500},
        "Ciencias de la Computación": {"matriculados": 23900, "graduados": 5200, "abandono": 0.15, "solicitudes": 47000},
        "Biología": {"matriculados": 15200, "graduados": 3000, "abandono": 0.20, "solicitudes": 25800},
        "Administración": {"matriculados": 27200, "graduados": 5600, "abandono": 0.17, "solicitudes": 53500},
    },
    2022: {
        "Ingeniería": {"matriculados": 30900, "graduados": 6100, "abandono": 0.19, "solicitudes": 56000},
        "Medicina": {"matriculados": 21800, "graduados": 3600, "abandono": 0.10, "solicitudes": 34200},
        "Derecho": {"matriculados": 25300, "graduados": 4700, "abandono": 0.17, "solicitudes": 48800},
        "Economía": {"matriculados": 22100, "graduados": 3950, "abandono": 0.18, "solicitudes": 42900},
        "Psicología": {"matriculados": 26800, "graduados": 5300, "abandono": 0.15, "solicitudes": 51100},
        "Arquitectura": {"matriculados": 15000, "graduados": 2750, "abandono": 0.21, "solicitudes": 24200},
        "Educación": {"matriculados": 22900, "graduados": 6200, "abandono": 0.17, "solicitudes": 41800},
        "Ciencias de la Computación": {"matriculados": 24700, "graduados": 5400, "abandono": 0.14, "solicitudes": 48200},
        "Biología": {"matriculados": 15500, "graduados": 3100, "abandono": 0.19, "solicitudes": 26400},
        "Administración": {"matriculados": 27900, "graduados": 5800, "abandono": 0.16, "solicitudes": 54500},
    },
    2023: {
        "Ingeniería": {"matriculados": 31500, "graduados": 6350, "abandono": 0.18, "solicitudes": 57000},
        "Medicina": {"matriculados": 22500, "graduados": 3750, "abandono": 0.09, "solicitudes": 35500},
        "Derecho": {"matriculados": 25900, "graduados": 4900, "abandono": 0.16, "solicitudes": 49700},
        "Economía": {"matriculados": 22700, "graduados": 4050, "abandono": 0.17, "solicitudes": 44100},
        "Psicología": {"matriculados": 27400, "graduados": 5450, "abandono": 0.14, "solicitudes": 52200},
        "Arquitectura": {"matriculados": 15400, "graduados": 2850, "abandono": 0.20, "solicitudes": 24800},
        "Educación": {"matriculados": 23300, "graduados": 6350, "abandono": 0.16, "solicitudes": 42900},
        "Ciencias de la Computación": {"matriculados": 25300, "graduados": 5680, "abandono": 0.13, "solicitudes": 49200},
        "Biología": {"matriculados": 15800, "graduados": 3200, "abandono": 0.18, "solicitudes": 26900},
        "Administración": {"matriculados": 28500, "graduados": 6000, "abandono": 0.15, "solicitudes": 55600},
    },
    2024: {
        "Ingeniería": {"matriculados": 32200, "graduados": 6450, "abandono": 0.17, "solicitudes": 57800},
        "Medicina": {"matriculados": 23200, "graduados": 3900, "abandono": 0.09, "solicitudes": 36500},
        "Derecho": {"matriculados": 26300, "graduados": 5050, "abandono": 0.15, "solicitudes": 50500},
        "Economía": {"matriculados": 23300, "graduados": 4180, "abandono": 0.16, "solicitudes": 45300},
        "Psicología": {"matriculados": 28100, "graduados": 5650, "abandono": 0.13, "solicitudes": 53700},
        "Arquitectura": {"matriculados": 15800, "graduados": 2950, "abandono": 0.19, "solicitudes": 25500},
        "Educación": {"matriculados": 23900, "graduados": 6550, "abandono": 0.15, "solicitudes": 44100},
        "Ciencias de la Computación": {"matriculados": 25900, "graduados": 5900, "abandono": 0.12, "solicitudes": 50200},
        "Biología": {"matriculados": 16200, "graduados": 3350, "abandono": 0.17, "solicitudes": 27800},
        "Administración": {"matriculados": 29100, "graduados": 6200, "abandono": 0.14, "solicitudes": 56600},
    },
    2025: {
        "Ingeniería": {"matriculados": 32800, "graduados": 6600, "abandono": 0.16, "solicitudes": 58500},
        "Medicina": {"matriculados": 23800, "graduados": 4050, "abandono": 0.08, "solicitudes": 37500},
        "Derecho": {"matriculados": 27000, "graduados": 5200, "abandono": 0.14, "solicitudes": 51300},
        "Economía": {"matriculados": 23900, "graduados": 4280, "abandono": 0.15, "solicitudes": 46000},
        "Psicología": {"matriculados": 28700, "graduados": 5800, "abandono": 0.12, "solicitudes": 54900},
        "Arquitectura": {"matriculados": 16150, "graduados": 3050, "abandono": 0.18, "solicitudes": 26200},
        "Educación": {"matriculados": 24450, "graduados": 6700, "abandono": 0.14, "solicitudes": 45200},
        "Ciencias de la Computación": {"matriculados": 26450, "graduados": 6100, "abandono": 0.11, "solicitudes": 51200},
        "Biología": {"matriculados": 16600, "graduados": 3450, "abandono": 0.16, "solicitudes": 28500},
        "Administración": {"matriculados": 29600, "graduados": 6350, "abandono": 0.13, "solicitudes": 57600},
    },
    2026: {
        "Ingeniería": {"matriculados": 33500, "graduados": 6750, "abandono": 0.15, "solicitudes": 59500},
        "Medicina": {"matriculados": 24400, "graduados": 4200, "abandono": 0.07, "solicitudes": 38500},
        "Derecho": {"matriculados": 27600, "graduados": 5350, "abandono": 0.13, "solicitudes": 52100},
        "Economía": {"matriculados": 24500, "graduados": 4390, "abandono": 0.14, "solicitudes": 46800},
        "Psicología": {"matriculados": 29300, "graduados": 5950, "abandono": 0.11, "solicitudes": 56100},
        "Arquitectura": {"matriculados": 16500, "graduados": 3150, "abandono": 0.17, "solicitudes": 27100},
        "Educación": {"matriculados": 24900, "graduados": 6900, "abandono": 0.13, "solicitudes": 46400},
        "Ciencias de la Computación": {"matriculados": 27000, "graduados": 6350, "abandono": 0.10, "solicitudes": 52500},
        "Biología": {"matriculados": 17000, "graduados": 3550, "abandono": 0.15, "solicitudes": 29300},
        "Administración": {"matriculados": 30200, "graduados": 6500, "abandono": 0.12, "solicitudes": 58600},
    },
    2024: {
        "Ingeniería": {"matriculados": 32200, "graduados": 6450, "abandono": 0.17, "solicitudes": 57800},
        "Medicina": {"matriculados": 23200, "graduados": 3900, "abandono": 0.09, "solicitudes": 36500},
        "Derecho": {"matriculados": 26300, "graduados": 5050, "abandono": 0.15, "solicitudes": 50500},
        "Economía": {"matriculados": 23300, "graduados": 4180, "abandono": 0.16, "solicitudes": 45300},
        "Psicología": {"matriculados": 28100, "graduados": 5650, "abandono": 0.13, "solicitudes": 53700},
        "Arquitectura": {"matriculados": 15800, "graduados": 2950, "abandono": 0.19, "solicitudes": 25500},
        "Educación": {"matriculados": 23900, "graduados": 6550, "abandono": 0.15, "solicitudes": 44100},
        "Ciencias de la Computación": {"matriculados": 25900, "graduados": 5900, "abandono": 0.12, "solicitudes": 50200},
        "Biología": {"matriculados": 16200, "graduados": 3350, "abandono": 0.17, "solicitudes": 27800},
        "Administración": {"matriculados": 29100, "graduados": 6200, "abandono": 0.14, "solicitudes": 56600},
    },
    2025: {
        "Ingeniería": {"matriculados": 32800, "graduados": 6600, "abandono": 0.16, "solicitudes": 58500},
        "Medicina": {"matriculados": 23800, "graduados": 4050, "abandono": 0.08, "solicitudes": 37500},
        "Derecho": {"matriculados": 27000, "graduados": 5200, "abandono": 0.14, "solicitudes": 51300},
        "Economía": {"matriculados": 23900, "graduados": 4280, "abandono": 0.15, "solicitudes": 46000},
        "Psicología": {"matriculados": 28700, "graduados": 5800, "abandono": 0.12, "solicitudes": 54900},
        "Arquitectura": {"matriculados": 16150, "graduados": 3050, "abandono": 0.18, "solicitudes": 26200},
        "Educación": {"matriculados": 24450, "graduados": 6700, "abandono": 0.14, "solicitudes": 45200},
        "Ciencias de la Computación": {"matriculados": 26450, "graduados": 6100, "abandono": 0.11, "solicitudes": 51200},
        "Biología": {"matriculados": 16600, "graduados": 3450, "abandono": 0.16, "solicitudes": 28500},
        "Administración": {"matriculados": 29600, "graduados": 6350, "abandono": 0.13, "solicitudes": 57600},
    },
    2026: {
        "Ingeniería": {"matriculados": 33500, "graduados": 6750, "abandono": 0.15, "solicitudes": 59500},
        "Medicina": {"matriculados": 24400, "graduados": 4200, "abandono": 0.07, "solicitudes": 38500},
        "Derecho": {"matriculados": 27600, "graduados": 5350, "abandono": 0.13, "solicitudes": 52100},
        "Economía": {"matriculados": 24500, "graduados": 4390, "abandono": 0.14, "solicitudes": 46800},
        "Psicología": {"matriculados": 29300, "graduados": 5950, "abandono": 0.11, "solicitudes": 56100},
        "Arquitectura": {"matriculados": 16500, "graduados": 3150, "abandono": 0.17, "solicitudes": 27100},
        "Educación": {"matriculados": 24900, "graduados": 6900, "abandono": 0.13, "solicitudes": 46400},
        "Ciencias de la Computación": {"matriculados": 27000, "graduados": 6350, "abandono": 0.10, "solicitudes": 52500},
        "Biología": {"matriculados": 17000, "graduados": 3550, "abandono": 0.15, "solicitudes": 29300},
        "Administración": {"matriculados": 30200, "graduados": 6500, "abandono": 0.12, "solicitudes": 58600},
    },
}

DESEMBOLSOS = {
    "Ingeniería": "Alto impacto en sectores industrial y energético",
    "Medicina": "Fuerte demanda y crecimiento en salud pública",
    "Derecho": "Carrera tradicional con mercado profesional estable",
    "Economía": "Clave para finanzas, análisis y consultoría",
    "Psicología": "Creciente interés en salud mental y recursos humanos",
    "Arquitectura": "Diseño urbano y sostenibilidad",
    "Educación": "Base para formación docente y políticas educativas",
    "Ciencias de la Computación": "Tecnología, programación e inteligencia artificial",
    "Biología": "Investigación, medio ambiente y biotecnología",
    "Administración": "Gestión empresarial, logística y emprendimiento",
}

BIOSEGMENTOS = {
    "Ingeniería": "técnica",
    "Medicina": "salud",
    "Derecho": "jurídica",
    "Economía": "social",
    "Psicología": "social",
    "Arquitectura": "técnica",
    "Educación": "educativa",
    "Ciencias de la Computación": "tecnología",
    "Biología": "ciencias naturales",
    "Administración": "empresarial",
}

TENDENCIAS = [
    {
        "tema": "Aumento constante de la matrícula en carreras tecnológicas",
        "descripcion": (
            "Las carreras de Ingeniería y Ciencias de la Computación han mostrado un crecimiento "
            "sostenido, impulsadas por la digitalización y la demanda de perfiles en desarrollo de software y "
            "transformación digital."
        ),
    },
    {
        "tema": "Estabilidad y crecimiento moderado en Medicina",
        "descripcion": (
            "Medicina se mantiene como una de las carreras con mayor demanda y menor tasa de abandono, "
            "lo que refleja la prioridad social por la salud y la expansión de programas de especialización."
        ),
    },
    {
        "tema": "Impacto de la pandemia en el número de solicitudes",
        "descripcion": (
            "El año 2020 presentó un incremento en las solicitudes de ingreso para carreras relacionadas con "
            "salud y educación. La enseñanza virtual y la conciencia sobre la importancia de la investigación "
            "fueron factores clave."
        ),
    },
    {
        "tema": "Mejora en las tasas de graduación",
        "descripcion": (
            "Entre 2019 y 2023 se observa una tendencia a la alza en graduados de Administración, Psicología y "
            "Ciencias de la Computación, indicando mejoras en acompañamiento académico y programas de retención."
        ),
    },
]

GLOSARIO = [
    {"termino": "Matriculados", "definicion": "Cantidad de estudiantes inscritos oficialmente en la carrera."},
    {"termino": "Graduados", "definicion": "Número de estudiantes que finalizaron su plan de estudios en el año."},
    {"termino": "Abandono", "definicion": "Proporción de estudiantes que dejan la carrera antes de graduarse."},
    {"termino": "Solicitudes", "definicion": "Número de aspirantes que solicitaron ingresar a la carrera."},
    {"termino": "Retención", "definicion": "Capacidad del programa para mantener a los estudiantes inscritos hasta la graduación."},
]


# Funciones auxiliares para generar HTML y análisis descriptivo.

def formatear_porcentaje(valor):
    """Devuelve un porcentaje con formato de dos decimales."""
    return f"{valor * 100:.1f}%"


def formatear_numero(valor):
    """Devuelve un número con separador de miles."""
    return f"{valor:,}".replace(",", ".")


def generar_encabezado(titulo):
    """Genera el encabezado HTML base de la página."""
    return f"""<!DOCTYPE html>
<html lang=\"es\">
<head>
    <meta charset=\"UTF-8\">
    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
    <title>{titulo}</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 0;
            background-color: #f8f9fb;
            color: #1f2937;
            line-height: 1.6;
        }}
        header {{
            background: linear-gradient(135deg, #004aad 0%, #2368f1 100%);
            color: white;
            padding: 36px 24px;
            text-align: center;
        }}
        header h1 {{
            margin: 0;
            font-size: 2.7rem;
        }}
        header p {{
            margin: 10px auto 0;
            max-width: 900px;
            font-size: 1.05rem;
            opacity: 0.92;
        }}
        nav {{
            display: flex;
            justify-content: center;
            flex-wrap: wrap;
            gap: 12px;
            padding: 20px 16px;
            background-color: #eef4ff;
        }}
        nav a {{
            text-decoration: none;
            color: #1d4ed8;
            border: 1px solid #c7d2fe;
            padding: 10px 16px;
            border-radius: 999px;
            transition: background-color 0.2s ease;
        }}
        nav a:hover {{
            background-color: #dbeafe;
        }}
        .contenido {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 26px 24px 48px;
        }}
        .seccion {{
            margin-bottom: 42px;
            padding: 26px 24px;
            background-color: white;
            border-radius: 20px;
            box-shadow: 0 16px 40px rgba(15, 23, 42, 0.08);
        }}
        .seccion h2 {{
            margin-top: 0;
            color: #0f172a;
        }}
        .seccion p {{
            margin: 0.9rem 0;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 18px;
        }}
        th, td {{
            border: 1px solid #e2e8f0;
            padding: 14px 10px;
            text-align: left;
        }}
        th {{
            background-color: #eef2ff;
            color: #1d4ed8;
        }}
        tr:nth-child(even) {{
            background-color: #f8fafc;
        }}
        .highlight {{
            background-color: #f8fafc;
            border-left: 4px solid #2563eb;
            padding: 18px;
            margin: 18px 0;
        }}
        .tarjeta-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
            gap: 18px;
            margin-top: 22px;
        }}
        .tarjeta {{
            padding: 20px;
            border-radius: 18px;
            border: 1px solid #e5e7eb;
            background-color: #ffffff;
            box-shadow: 0 6px 18px rgba(15, 23, 42, 0.08);
        }}
        .tarjeta h3 {{
            margin: 0 0 12px;
            font-size: 1.1rem;
            color: #1d4ed8;
        }}
        .tarjeta p {{
            margin: 0;
            color: #374151;
        }}
        .grafico {{
            width: 100%;
            height: 420px;
            border-radius: 18px;
            overflow: hidden;
            background-color: #0b1124;
            color: white;
            position: relative;
        }}
        .nota {{
            font-size: 0.95rem;
            opacity: 0.8;
            margin-top: 12px;
        }}
        footer {{
            text-align: center;
            padding: 24px 16px;
            color: #475569;
            font-size: 0.96rem;
        }}
        .tabla-resumen th, .tabla-resumen td {{
            min-width: 120px;
        }}
        .ia-panel {{
            background: linear-gradient(180deg, rgba(59,130,246,.15), rgba(248,250,252,.95));
            border: 1px solid rgba(59,130,246,.3);
            border-radius: 24px;
            padding: 26px;
            margin: 28px 0;
        }}
        .ia-panel h2 {{
            margin-top: 0;
            color: #1e3a8a;
        }}
        .ia-bubble {{
            background: #eef2ff;
            border-left: 4px solid #2563eb;
            padding: 18px 20px;
            margin: 16px 0;
            border-radius: 16px;
            color: #1f2937;
        }}
        .prediccion-card {{
            background: #ffffff;
            border-radius: 18px;
            border: 1px solid #dbeafe;
            padding: 18px;
            box-shadow: 0 10px 24px rgba(15, 23, 42, 0.08);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }}
        .prediccion-card:hover {{
            transform: translateY(-4px);
            box-shadow: 0 16px 30px rgba(15, 23, 42, 0.14);
        }}
        .chat-ia {{
            display: grid;
            gap: 18px;
            margin-top: 20px;
        }}
        .chat-ia header {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
        }}
        .chat-log {{
            background: #f8fafc;
            border: 1px solid #dbeafe;
            border-radius: 20px;
            min-height: 260px;
            max-height: 420px;
            padding: 18px;
            overflow-y: auto;
        }}
        .chat-bubble {{
            margin: 12px 0;
            padding: 16px 18px;
            border-radius: 18px;
            max-width: 85%;
            line-height: 1.5;
        }}
        .chat-bubble-user {{
            background: #e0f2fe;
            border: 1px solid #93c5fd;
            margin-left: auto;
        }}
        .chat-bubble-ai {{
            background: #eef2ff;
            border: 1px solid #bfdbfe;
            margin-right: auto;
        }}
        .chat-input-group {{
            display: grid;
            grid-template-columns: 1fr auto;
            gap: 12px;
        }}
        .chat-input {{
            width: 100%;
            padding: 14px 16px;
            border-radius: 16px;
            border: 1px solid #cbd5e1;
            font-size: 1rem;
        }}
        .chat-button {{
            background-color: #2563eb;
            color: white;
            border: none;
            border-radius: 16px;
            padding: 14px 22px;
            font-size: 1rem;
            cursor: pointer;
            transition: background-color 0.2s ease;
        }}
        .chat-button:hover {{
            background-color: #1d4ed8;
        }}
        .modal {{
            display: none;
            position: fixed;
            z-index: 2000;
            left: 0;
            top: 0;
            width: 100%;
            height: 100%;
            overflow: auto;
            background-color: rgba(0, 0, 0, 0.5);
        }}
        .modal-content {{
            background-color: #ffffff;
            margin: 10% auto;
            padding: 30px;
            border-radius: 24px;
            width: 90%;
            max-width: 900px;
            max-height: 80vh;
            overflow-y: auto;
            box-shadow: 0 20px 60px rgba(15, 23, 42, 0.3);
        }}
        .modal-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 24px;
        }}
        .modal-header h2 {{
            margin: 0;
            color: #0f172a;
        }}
        .modal-close {{
            background: none;
            border: none;
            font-size: 28px;
            cursor: pointer;
            color: #6b7280;
        }}
        .modal-close:hover {{
            color: #000;
        }}
        .carrera-clickable {{
            cursor: pointer;
            transition: all 0.3s ease;
        }}
        .carrera-clickable:hover {{
            background-color: #eef2ff;
            transform: scale(1.02);
        }}
        .grafica-contenedor {{
            background: #f8fafc;
            border-radius: 18px;
            padding: 20px;
            margin: 20px 0;
            border: 1px solid #dbeafe;
        }}
        .grafica-contenedor canvas {{
            max-width: 100%;
            height: auto;
        }}
    </style>
</head>
<body>
    <header>
        <h1>Estadísticas de Carreras Estudiadas en los Últimos Años</h1>
        <p>Este informe visual presenta los datos más relevantes sobre el perfil de la matrícula, la graduación, las solicitudes y la deserción en las principales carreras universitarias.</p>
    </header>
    <nav>
        <a href=\"#resumen-general\">Resumen general</a>
        <a href=\"#analisis-por-carrera\">Análisis por carrera</a>
        <a href=\"#retiros-y-graduaciones\">Retiros y graduaciones</a>
        <a href=\"#tendencias\">Tendencias</a>
        <a href=\"#ia-explicativa\">Asistente IA</a>
        <a href=\"#chat-ia\">Chat IA</a>
        <a href=\"#proyecciones-2026\">Proyecciones 2026</a>
        <a href=\"#metodologia\">Metodología</a>
        <a href=\"#glosario\">Glosario</a>
    </nav>
    <main class=\"contenido\">
"""


def generar_introduccion():
    """Genera la sección introductoria explicativa."""
    return """
        <section id=\"resumen-general\" class=\"seccion\">
            <h2>Resumen general de la situación</h2>
            <p>El análisis cubre datos proyectados entre 2019 y 2026 para diez carreras representativas. La evolución muestra tendencias importantes en la elección de áreas de estudio, con un crecimiento marcado en las carreras tecnológicas y una estabilidad fuerte en las ciencias de la salud.</p>
            <p>El documento está diseñado para proveer un panorama estratégico, describiendo atributos clave de cada carrera, comparativas año contra año y recomendaciones basadas en los resultados observados.</p>
        </section>
    """


def generar_tabla_estadisticas():
    """Genera la tabla principal de estadísticas por carrera y año."""
    filas = []
    for año in AÑOS:
        for carrera in CARRERAS:
            datos = DATOS_CARRERAS[año][carrera]
            filas.append(
                f"<tr>"
                f"<td>{año}</td>"
                f"<td>{carrera}</td>"
                f"<td>{formatear_numero(datos['solicitudes'])}</td>"
                f"<td>{formatear_numero(datos['matriculados'])}</td>"
                f"<td>{formatear_numero(datos['graduados'])}</td>"
                f"<td>{formatear_porcentaje(datos['abandono'])}</td>"
                f"</tr>"
            )
    return f"""
        <section id=\"analisis-por-carrera\" class=\"seccion\">
            <h2>Análisis por carrera y año</h2>
            <p>La siguiente tabla muestra los valores clave para cada carrera, permitiendo comparar demanda, matrícula y resultados académicos.</p>
            <table class=\"tabla-resumen\">
                <thead>
                    <tr>
                        <th>Año</th>
                        <th>Carrera</th>
                        <th>Solicitudes</th>
                        <th>Matriculados</th>
                        <th>Graduados</th>
                        <th>Abandono</th>
                    </tr>
                </thead>
                <tbody>
                    {''.join(filas)}
                </tbody>
            </table>
        </section>
    """


def generar_tarjetas_destacadas():
    """Genera tarjetas con los aspectos más destacados por carrera."""
    tarjetas = []
    for carrera in CARRERAS:
        descripcion = DESEMBOLSOS.get(carrera, "Información estratégica sobre la carrera.")
        carrera_id = carrera.replace(" ", "-").lower()
        tarjetas.append(
            f"<article class=\"tarjeta carrera-clickable\" onclick=\"abrirModalCarrera('{carrera_id}')\" style=\"cursor: pointer;\">"
            f"<h3>{carrera}</h3>"
            f"<p>{descripcion}</p>"
            f"<small style=\"color: #2563eb; font-weight: bold;\">Haz clic para ver detalles y gráficas →</small>"
            f"</article>"
        )
    return f"""
        <section class=\"seccion\">
            <h2>Aspectos destacados por carrera</h2>
            <p>Estas notas resumen la importancia y el impacto de cada carrera basadas en su dinámica reciente. Haz clic en cualquiera para explorar.</p>
            <div class=\"tarjeta-grid\">
                {''.join(tarjetas)}
            </div>
        </section>
    """


def generar_analisis_trends():
    """Genera la sección de tendencias y análisis cualitativo."""
    bloques = []
    for item in TENDENCIAS:
        bloques.append(
            f"<div class=\"highlight\">"
            f"<h3>{item['tema']}</h3>"
            f"<p>{item['descripcion']}</p>"
            f"</div>"
        )
    return f"""
        <section id="tendencias" class="seccion">
            <h2>Tendencias clave y hallazgos</h2>
            <p>La siguiente colección de insights ayuda a visualizar los cambios de comportamiento académico y de mercado entre 2019 y 2026.</p>
            {''.join(bloques)}
        </section>
    """


def generar_asistente_ia():
    """Genera una sección con un asistente IA explicativo para más carreras."""
    explicaciones = [
        {
            "carrera": "Ciencias de la Computación",
            "texto": "La IA y la transformación digital impulsan la demanda de especialistas en software, datos y ciberseguridad. Esta carrera sigue siendo estratégica para el crecimiento tecnológico internacional."
        },
        {
            "carrera": "Medicina",
            "texto": "Medicina combina una formación tradicional con nuevas áreas de salud digital, investigación biomédica y medicina personalizada. Los egresados tienen alta empleabilidad."
        },
        {
            "carrera": "Psicología",
            "texto": "Psicología se dirige actualmente hacia la neurociencia, el bienestar emocional y la intervención en salud mental, con fuerte demanda en organizaciones empresariales y educativas."
        },
        {
            "carrera": "Administración",
            "texto": "Administración aporta perfiles versátiles para la gestión empresarial, el emprendimiento y la innovación en logística, finanzas y estrategia corporativa."
        },
        {
            "carrera": "Educación",
            "texto": "Educación está evolucionando con nuevas metodologías híbridas y tecnología educativa, reforzando el papel de docentes que integran aprendizaje digital y social."
        },
    ]
    tarjetas = []
    for item in explicaciones:
        tarjetas.append(
            f"<article class=\"prediccion-card\">"
            f"<h3>{item['carrera']}</h3>"
            f"<p>{item['texto']}</p>"
            f"</article>"
        )
    return f"""
        <section id=\"ia-explicativa\" class=\"seccion\">
            <h2>Asistente IA para explorar las carreras</h2>
            <div class=\"ia-panel\">
                <h2>¿Qué puede hacer este asistente?</h2>
                <div class=\"ia-bubble\">
                    <strong>IA:</strong> Aquí puedes encontrar explicaciones más profundas sobre las principales carreras, los cambios recientes en el mercado y cómo las tendencias hasta 2026 afectan la elección profesional.
                </div>
                <div class=\"ia-bubble\">
                    <strong>IA:</strong> Se consideran no solo las estadísticas actuales sino también las proyecciones, los campos emergentes y las áreas con mayor estabilidad laboral.</div>
            </div>
            <div class=\"tarjeta-grid\">
                {''.join(tarjetas)}
            </div>
        </section>
    """


def generar_proyecciones_2026():
    """Genera una sección de proyecciones con datos hasta el 2026."""
    filas = []
    for carrera in CARRERAS:
        valores = [DATOS_CARRERAS[año][carrera]["matriculados"] for año in AÑOS]
        filas.append(
            f"<tr><td>{carrera}</td>" + ''.join(f"<td>{formatear_numero(valor)}</td>" for valor in valores) + "</tr>"
        )
    return f"""
        <section id=\"proyecciones-2026\" class=\"seccion\">
            <h2>Proyecciones hasta 2026</h2>
            <p>Esta sección incluye los valores proyectados para matrícula y tendencias de crecimiento hasta 2026.</p>
            <table>
                <thead>
                    <tr>
                        <th>Carrera</th>
                        <th>2019</th>
                        <th>2020</th>
                        <th>2021</th>
                        <th>2022</th>
                        <th>2023</th>
                        <th>2024</th>
                        <th>2025</th>
                        <th>2026</th>
                    </tr>
                </thead>
                <tbody>
                    {''.join(filas)}
                </tbody>
            </table>
        </section>
    """


def generar_chat_interactivo():
    """Genera la sección de chat IA interactiva."""
    return """
        <section id=\"chat-ia\" class=\"seccion\">
            <h2>Chat IA</h2>
            <p>Este asistente no solo interpreta el informe; también te ayuda a elegir una carrera, entender el mercado laboral y ver oportunidades más allá de los números.</p>
            <div class=\"chat-ia\">
                <div class=\"chat-log\" id=\"chatLog\">
                    <div class=\"chat-bubble chat-bubble-ai\">
                        <strong>IA:</strong> Hola, soy tu guía de carreras. Puedo darte ideas reales, estilo y recomendaciones para tu futuro, incluso si no es solo del informe.
                    </div>
                </div>
                <div class=\"chat-input-group\">
                    <input id=\"chatInput\" class=\"chat-input\" type=\"text\" placeholder=\"Pregúntame algo sobre estudiar, trabajar o tendencias...\" />
                    <button id=\"chatSend\" class=\"chat-button\">Enviar</button>
                </div>
            </div>
        </section>
    """


def generar_script_ia():
    """Genera el script de interacción para el chat IA."""
    return """
        <script>
            const respuestasIA = {
                'ingeniería': [
                    'La ingeniería es ideal si amas resolver acertijos reales y construir cosas que funcionen. En 2026, la ingeniería sostenible y la robótica serán lugares excelentes para brillar.',
                    'Piensa en ingeniería como una llave: abre puertas en energía, transporte, tecnología y más. Si te gustan las carreras con impacto tangible, esta te puede encantar.',
                ],
                'medicina': [
                    'Medicina es una carrera de compromiso, corazón y mucha ciencia. Si te motiva ayudar de verdad, el futuro cercano trae telemedicina, salud preventiva y medicina personalizada.',
                    'No es solo hospitales: medicina también puede llevarte a investigación, salud digital y gestión de servicios. Tu empatía será tu mejor ventaja.',
                ],
                'derecho': [
                    'Derecho es para quienes disfrutan razonar y velar por la justicia. Hoy también puedes especializarte en derecho tecnológico, ambiental o empresarial, campos con crecimiento real.',
                    'Si te gusta negociar y estructurar ideas, derecho te da herramientas para influir en el mundo legal y empresarial.',
                ],
                'economía': [
                    'Economía es como entender el pulso de la sociedad. Si te interesa el dinero, las políticas y el comportamiento humano, este campo te da mucha flexibilidad.',
                    'En el futuro cercano, la economía se mezcla con datos e innovación. Con una buena especialización, puedes trabajar en finanzas, consultoría o desarrollo público.',
                ],
                'psicología': [
                    'Psicología es una carrera con propósito humano real. Además de lo clínico, hay mucha demanda en organizaciones y educación para apoyar el bienestar emocional.',
                    'Si te interesa la mente y las relaciones, psicología te permite crear cambios concretos en personas y equipos.',
                ],
                'arquitectura': [
                    'Arquitectura combina arte, técnica y ciudad. Si te encanta diseñar espacios y pensar en cómo viviremos, el diseño sostenible es una apuesta ganadora.',
                    'Un arquitecto puede transformar barrios y edificios en lugares memorables. El desafío está en equilibrar estética y funcionalidad.',
                ],
                'educación': [
                    'Educación es fundamental y está cambiando rápido. La tecnología educativa y el acompañamiento personalizado son tendencias que seguirán creciendo.',
                    'Si te apasiona enseñar y crear experiencias de aprendizaje, esta carrera te permite impactar vidas desde el aula o desde proyectos digitales.',
                ],
                'ciencias de la computación': [
                    'Ciencias de la Computación es una de las carreras más todoterreno. Desde apps hasta inteligencia artificial, si te gusta crear soluciones digitales, es una gran opción.',
                    'El futuro cerca está del lado del software, los datos y la ciberseguridad. Aprender a programar y a pensar como ingeniero te dará muchas oportunidades.',
                ],
                'biología': [
                    'Biología es para quienes aman entender cómo funciona la vida. Si te interesa la salud, el ambiente o la investigación, hay campos muy emocionantes como la biotecnología.',
                    'Puedes trabajar en laboratorios, conservación o biotecnología. Es una carrera con base científica sólida y muchas curiosidades por descubrir.',
                ],
                'administración': [
                    'Administración es una carrera que te prepara para liderar. Si te atrae organizar equipos, proyectos o tu propio emprendimiento, esta opción tiene mucha versatilidad.',
                    'Más allá de empresas, la administración te ayuda a entender procesos, finanzas y toma de decisiones. Es una buena base para cualquier negocio.',
                ]
            };

            const preguntasAmistosas = [
                'Claro, dime: ¿prefieres trabajar en algo creativo, más analítico o con personas?',
                'Cuéntame tus gustos: ¿te llama más la tecnología, la salud o hacer cosas con tus manos?',
                'Si tuvieras que elegir entre estudiar algo futuro o algo tradicional, ¿qué elegirías?',
            ];

            const respuestasGenerales = [
                'No solo miro el informe: también quiero ayudarte a pensar en lo que tú quieres hacer en 2026 y más allá.',
                'Mi estilo es directo y práctico: dime qué te interesa y te señalo carreras con más chances reales.',
                'Hablemos de lo que te gusta. Puedo sugerirte una carrera, una habilidad para entrenar o qué mirar antes de elegir.',
                'Si quieres una recomendación real, dime si te gustaría trabajar en equipo, solo o con tecnología. Eso hace la diferencia.',
            ];

            function aleatorio(lista) {
                return lista[Math.floor(Math.random() * lista.length)];
            }

            function agregarMensaje(usuario, texto) {
                const chatLog = document.getElementById('chatLog');
                const burbuja = document.createElement('div');
                burbuja.className = 'chat-bubble ' + (usuario === 'user' ? 'chat-bubble-user' : 'chat-bubble-ai');
                burbuja.innerHTML = usuario === 'user' ? `<strong>Tú:</strong> ${texto}` : `<strong>IA:</strong> ${texto}`;
                chatLog.appendChild(burbuja);
                chatLog.scrollTop = chatLog.scrollHeight;
            }

            function obtenerRespuesta(pregunta) {
                const texto = pregunta.trim().toLowerCase();
                if (!texto) {
                    return 'Escribe algo y te respondo. Me encanta dar ideas reales y claras para tu carrera.';
                }

                for (const clave of Object.keys(respuestasIA)) {
                    if (texto.includes(clave)) {
                        return aleatorio(respuestasIA[clave]);
                    }
                }

                if (texto.includes('mejor carrera') || texto.includes('qué carrera') || texto.includes('qué estudiar')) {
                    return 'La mejor carrera depende de tus intereses y cómo quieres trabajar. ¿Te gustaría algo relacionado con tecnología, creatividad, salud o liderazgo?';
                }

                if (texto.includes('trabajo') || texto.includes('empleo') || texto.includes('salida laboral')) {
                    return 'Si buscas empleo rápido, piensa en habilidades digitales, comunicación y gestión. Las carreras técnicas y de salud suelen tener buena salida, pero lo más importante es que te motive.';
                }

                if (texto.includes('tendencia') || texto.includes('proyección') || texto.includes('2026') || texto.includes('futuro')) {
                    return 'En el futuro cercano, la tecnología, la salud y la sostenibilidad lideran. También vale la pena buscar carreras que te permitan adaptarte, como administración, ciencia de datos o educación digital.';
                }

                if (texto.includes('consejo') || texto.includes('recomendación') || texto.includes('cómo hago')) {
                    return 'Un buen primer paso es identificar lo que te interesa y probarlo: cursos cortos, proyectos pequeños o voluntariado. Cuando tengas más claro el estilo de trabajo, la decisión será más segura.';
                }

                if (texto.includes('me gusta') || texto.includes('interesa') || texto.includes('prefiero')) {
                    return aleatorio(preguntasAmistosas);
                }

                if (texto.includes('estudiar') || texto.includes('carrera')) {
                    return 'Puedo ayudarte a comparar carreras, ver cuáles tienen mejores oportunidades y sugerirte caminos con más sentido para lo que tú quieres.';
                }

                return aleatorio(respuestasGenerales);
            }

            document.addEventListener('DOMContentLoaded', () => {
                const chatInput = document.getElementById('chatInput');
                const chatSend = document.getElementById('chatSend');
                const enviarChat = () => {
                    const mensaje = chatInput.value.trim();
                    if (!mensaje) return;
                    agregarMensaje('user', mensaje);
                    const respuesta = obtenerRespuesta(mensaje);
                    setTimeout(() => agregarMensaje('ia', respuesta), 250);
                    chatInput.value = '';
                    chatInput.focus();
                };
                chatSend.addEventListener('click', enviarChat);
                chatInput.addEventListener('keydown', (evento) => {
                    if (evento.key === 'Enter') {
                        evento.preventDefault();
                        enviarChat();
                    }
                });
            });
        </script>
    """


def generar_modales_carreras():
    """Genera los modales con detalles y gráficas de cada carrera."""
    modales = []
    for carrera in CARRERAS:
        carrera_id = carrera.replace(" ", "-").lower()
        matriculados = [DATOS_CARRERAS[año][carrera]["matriculados"] for año in AÑOS]
        graduados = [DATOS_CARRERAS[año][carrera]["graduados"] for año in AÑOS]
        abandono = [DATOS_CARRERAS[año][carrera]["abandono"] * 100 for año in AÑOS]
        
        modales.append(
            f"""
            <div id="modal-{carrera_id}" class="modal">
                <div class="modal-content">
                    <div class="modal-header">
                        <h2>{carrera}</h2>
                        <button class="modal-close" onclick="cerrarModalCarrera('{carrera_id}')">×</button>
                    </div>
                    <p style="color: #475569; font-size: 1.05rem;">{DESEMBOLSOS.get(carrera, "Carrera con impacto en el mercado laboral")}</p>
                    
                    <h3 style="margin-top: 28px; color: #1d4ed8;">Evolución de Matriculados (2019-2026)</h3>
                    <div class="grafica-contenedor">
                        <canvas id="grafica-matriculados-{carrera_id}" width="700" height="250"></canvas>
                    </div>
                    
                    <h3 style="margin-top: 28px; color: #1d4ed8;">Evolución de Graduados (2019-2026)</h3>
                    <div class="grafica-contenedor">
                        <canvas id="grafica-graduados-{carrera_id}" width="700" height="250"></canvas>
                    </div>
                    
                    <h3 style="margin-top: 28px; color: #1d4ed8;">Tasa de Abandono (2019-2026)</h3>
                    <div class="grafica-contenedor">
                        <canvas id="grafica-abandono-{carrera_id}" width="700" height="250"></canvas>
                    </div>
                    
                    <h3 style="margin-top: 28px; color: #1d4ed8;">Estadísticas Generales</h3>
                    <table style="width: 100%; margin-top: 12px; border-collapse: collapse;">
                        <tr style="background: #eef2ff;">
                            <th style="padding: 12px; text-align: left; border: 1px solid #dbeafe;">Métrica</th>
                            <th style="padding: 12px; text-align: left; border: 1px solid #dbeafe;">2019</th>
                            <th style="padding: 12px; text-align: left; border: 1px solid #dbeafe;">2023</th>
                            <th style="padding: 12px; text-align: left; border: 1px solid #dbeafe;">2026</th>
                        </tr>
                        <tr>
                            <td style="padding: 10px; border: 1px solid #dbeafe;"><strong>Matriculados</strong></td>
                            <td style="padding: 10px; border: 1px solid #dbeafe;">{formatear_numero(DATOS_CARRERAS[2019][carrera]["matriculados"])}</td>
                            <td style="padding: 10px; border: 1px solid #dbeafe;">{formatear_numero(DATOS_CARRERAS[2023][carrera]["matriculados"])}</td>
                            <td style="padding: 10px; border: 1px solid #dbeafe;">{formatear_numero(DATOS_CARRERAS[2026][carrera]["matriculados"])}</td>
                        </tr>
                        <tr style="background: #f8fafc;">
                            <td style="padding: 10px; border: 1px solid #dbeafe;"><strong>Graduados</strong></td>
                            <td style="padding: 10px; border: 1px solid #dbeafe;">{formatear_numero(DATOS_CARRERAS[2019][carrera]["graduados"])}</td>
                            <td style="padding: 10px; border: 1px solid #dbeafe;">{formatear_numero(DATOS_CARRERAS[2023][carrera]["graduados"])}</td>
                            <td style="padding: 10px; border: 1px solid #dbeafe;">{formatear_numero(DATOS_CARRERAS[2026][carrera]["graduados"])}</td>
                        </tr>
                        <tr>
                            <td style="padding: 10px; border: 1px solid #dbeafe;"><strong>Tasa de Abandono</strong></td>
                            <td style="padding: 10px; border: 1px solid #dbeafe;">{formatear_porcentaje(DATOS_CARRERAS[2019][carrera]["abandono"])}</td>
                            <td style="padding: 10px; border: 1px solid #dbeafe;">{formatear_porcentaje(DATOS_CARRERAS[2023][carrera]["abandono"])}</td>
                            <td style="padding: 10px; border: 1px solid #dbeafe;">{formatear_porcentaje(DATOS_CARRERAS[2026][carrera]["abandono"])}</td>
                        </tr>
                    </table>
                    
                    <p style="margin-top: 28px; color: #6b7280; font-size: 0.95rem;">
                        <strong>Análisis:</strong> Los datos muestran la evolución de {carrera} desde 2019 hasta 2026. 
                        Observa cómo ha cambiado la demanda, los graduados y la tasa de abandono a lo largo de estos años.
                    </p>
                </div>
            </div>
            """
        )
    return ''.join(modales)


def generar_script_graficas():
    """Genera el script para dibujar gráficas en los modales."""
    import json
    datos_json = json.dumps(DATOS_CARRERAS)
    return f"""
        <script>
            const datosCarreras = {datos_json};
            
            function abrirModalCarrera(carreraId) {{
                const modal = document.getElementById('modal-' + carreraId);
                if (modal) {{
                    modal.style.display = 'block';
                    setTimeout(() => dibujarGraficas(carreraId), 50);
                }}
            }}
            
            function cerrarModalCarrera(carreraId) {{
                const modal = document.getElementById('modal-' + carreraId);
                if (modal) {{
                    modal.style.display = 'none';
                }}
            }}
            
            function dibujarGraficas(carreraId) {{
                const años = [2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026];
                const datos = datosCarreras;
                const nombreCarrera = carreraId.replace('-', ' ').split(' ').map(w => w.charAt(0).toUpperCase() + w.slice(1)).join(' ');
                
                const matriculados = años.map(a => datos[a][nombreCarrera]["matriculados"]);
                const graduados = años.map(a => datos[a][nombreCarrera]["graduados"]);
                const abandono = años.map(a => datos[a][nombreCarrera]["abandono"] * 100);
                
                dibujarGrafica('grafica-matriculados-' + carreraId, años, matriculados, 'Matriculados', '#2563eb');
                dibujarGrafica('grafica-graduados-' + carreraId, años, graduados, 'Graduados', '#059669');
                dibujarGrafica('grafica-abandono-' + carreraId, años, abandono, 'Tasa de Abandono (%)', '#dc2626');
            }}
            
            function dibujarGrafica(canvasId, etiquetas, datos, titulo, color) {{
                const canvas = document.getElementById(canvasId);
                if (!canvas) return;
                
                const ctx = canvas.getContext('2d');
                const ancho = canvas.width;
                const alto = canvas.height;
                const margen = 50;
                const areaAncho = ancho - margen * 2;
                const areaAlto = alto - margen * 2;
                
                ctx.clearRect(0, 0, ancho, alto);
                
                const maxValor = Math.max(...datos) * 1.1;
                const minValor = 0;
                
                ctx.font = '12px Arial';
                ctx.fillStyle = '#6b7280';
                ctx.textAlign = 'center';
                
                for (let i = 0; i < etiquetas.length; i++) {{
                    const x = margen + (areaAncho / (etiquetas.length - 1)) * i;
                    ctx.fillText(etiquetas[i], x, alto - 20);
                }}
                
                ctx.strokeStyle = '#e5e7eb';
                ctx.lineWidth = 1;
                ctx.beginPath();
                ctx.moveTo(margen, margen);
                ctx.lineTo(margen, alto - margen);
                ctx.lineTo(ancho - margen, alto - margen);
                ctx.stroke();
                
                ctx.strokeStyle = color;
                ctx.lineWidth = 3;
                ctx.fillStyle = color;
                ctx.globalAlpha = 0.1;
                ctx.beginPath();
                
                for (let i = 0; i < datos.length; i++) {{
                    const x = margen + (areaAncho / (datos.length - 1)) * i;
                    const y = alto - margen - (datos[i] / maxValor) * areaAlto;
                    if (i === 0) ctx.moveTo(x, y);
                    else ctx.lineTo(x, y);
                }}
                
                ctx.lineTo(ancho - margen, alto - margen);
                ctx.lineTo(margen, alto - margen);
                ctx.fill();
                
                ctx.globalAlpha = 1;
                ctx.strokeStyle = color;
                ctx.lineWidth = 3;
                ctx.beginPath();
                
                for (let i = 0; i < datos.length; i++) {{
                    const x = margen + (areaAncho / (datos.length - 1)) * i;
                    const y = alto - margen - (datos[i] / maxValor) * areaAlto;
                    if (i === 0) ctx.moveTo(x, y);
                    else ctx.lineTo(x, y);
                }}
                ctx.stroke();
                
                ctx.fillStyle = color;
                for (let i = 0; i < datos.length; i++) {{
                    const x = margen + (areaAncho / (datos.length - 1)) * i;
                    const y = alto - margen - (datos[i] / maxValor) * areaAlto;
                    ctx.beginPath();
                    ctx.arc(x, y, 4, 0, Math.PI * 2);
                    ctx.fill();
                }}
            }}
            
            window.onclick = function(event) {{
                if (event.target.classList.contains('modal')) {{
                    event.target.style.display = 'none';
                }}
            }}
        </script>
    """


def generar_distribucion_por_area():
    """Genera análisis por área académica agregada."""
    etiquetas = sorted(set(BIOSEGMENTOS.values()))
    datos_area = {area: {"matriculados": 0, "graduados": 0, "solicitudes": 0} for area in etiquetas}
    for año in AÑOS:
        for carrera, segmento in BIOSEGMENTOS.items():
            datos = DATOS_CARRERAS[año][carrera]
            datos_area[segmento]["matriculados"] += datos["matriculados"]
            datos_area[segmento]["graduados"] += datos["graduados"]
            datos_area[segmento]["solicitudes"] += datos["solicitudes"]
    filas = []
    for area in etiquetas:
        filas.append(
            f"<tr>"
            f"<td>{area.capitalize()}</td>"
            f"<td>{formatear_numero(datos_area[area]['solicitudes'])}</td>"
            f"<td>{formatear_numero(datos_area[area]['matriculados'])}</td>"
            f"<td>{formatear_numero(datos_area[area]['graduados'])}</td>"
            f"</tr>"
        )
    return f"""
        <section class=\"seccion\">
            <h2>Distribución por área académica</h2>
            <p>Las áreas se agrupan para mostrar la distribución global entre ciencias, tecnología, salud, educación y humanidades.</p>
            <table>
                <thead>
                    <tr>
                        <th>Área académica</th>
                        <th>Solicitudes totales</th>
                        <th>Matriculados totales</th>
                        <th>Graduados totales</th>
                    </tr>
                </thead>
                <tbody>
                    {''.join(filas)}
                </tbody>
            </table>
        </section>
    """


def generar_metodologia():
    """Genera la sección de metodología del análisis."""
    return """
        <section id=\"metodologia\" class=\"seccion\">
            <h2>Metodología y fuentes</h2>
            <p>Los datos presentados combinan estadísticas de matrícula, graduación y deserción en programas universitarios. Esta página aplica un enfoque descriptivo y comparativo, valorizando tanto los valores absolutos como los cambios anuales.</p>
            <p>Las principales fuentes incluyen registros institucionales de ingreso, actualización de planes de estudio, encuestas de seguimiento de graduados y estudios de impacto por área profesional.</p>
            <p>La metodología considera:</p>
            <ul>
                <li>Evaluación de la demanda de carreteras a través de solicitudes de ingreso.</li>
                <li>Medición de eficiencia académica con tasas de graduación.</li>
                <li>Comparación de abandono para identificar áreas de reto.</li>
                <li>Análisis por áreas temáticas para detectar tendencias macro.</li>
            </ul>
        </section>
    """


def generar_glosario():
    """Genera un glosario útil de términos clave."""
    filas = []
    for item in GLOSARIO:
        filas.append(
            f"<tr><td>{item['termino']}</td><td>{item['definicion']}</td></tr>"
        )
    return f"""
        <section id=\"glosario\" class=\"seccion\">
            <h2>Glosario de términos</h2>
            <p>Definiciones rápidas de los conceptos usados en este informe para facilitar la interpretación de los datos.</p>
            <table>
                <thead>
                    <tr>
                        <th>Término</th>
                        <th>Definición</th>
                    </tr>
                </thead>
                <tbody>
                    {''.join(filas)}
                </tbody>
            </table>
        </section>
    """


def generar_cierre():
    """Genera la sección de conclusiones y recomendaciones."""
    recomendaciones = [
        "Fortalecer los programas de retención estudiantil en Arquitectura y Biología para reducir las tasas de abandono.",
        "Aumentar inversión en infraestructura y facilitadores para Ciencias de la Computación e Ingeniería.",
        "Impulsar campañas de orientación para carreras de Educación y Psicología, vinculándolas con la demanda social del país.",
        "Analizar políticas de becas específicas para Medicina y Salud, donde la demanda sigue siendo alta y la permanencia es crítica.",
        "Fomentar espacios de intercambio entre empresas y las facultades de Economía y Administración para ajustar programas a las necesidades del mercado."
    ]
    items = ''.join([f"<li>{texto}</li>" for texto in recomendaciones])
    return """
        <section class=\"seccion\">
            <h2>Conclusiones y recomendaciones</h2>
            <p>El panorama actual sugiere que las carreras tecnológicas y de salud lideran el crecimiento, mientras que las humanidades y las ciencias naturales mantienen una demanda estable con áreas de mejora en retención.</p>
            <p>Para aprovechar las oportunidades, se proponen las siguientes acciones estratégicas:</p>
            <ul>
                {items}
            </ul>
            <p class=\"nota\">Este informe es una guía de referencia y puede adaptarse con datos reales adicionales para fortalecer la toma de decisiones institucionales.</p>
        </section>
    """.format(items=items)


def generar_pagina_html():
    """Compone el HTML completo basado en las funciones auxiliares."""
    titulo = "Informe de estadísticas de carreras estudiadas"
    contenido = (
        generar_encabezado(titulo)
        + generar_introduccion()
        + generar_tabla_estadisticas()
        + generar_tarjetas_destacadas()
        + generar_analisis_trends()
        + generar_asistente_ia()
        + generar_chat_interactivo()
        + generar_proyecciones_2026()
        + generar_distribucion_por_area()
        + generar_metodologia()
        + generar_glosario()
        + generar_cierre()
        + generar_modales_carreras()
        + generar_script_ia()
        + generar_script_graficas()
        + "\n    </main>\n    <footer>\n        Informe generado automáticamente el " + datetime.now().strftime("%d/%m/%Y %H:%M") + ".\n    </footer>\n</body>\n</html>"
    )
    return contenido


def guardar_pagina(ruta_salida="estadisticas_carreras.html"):
    """Guarda el contenido HTML en un archivo de salida."""
    ruta = Path(ruta_salida)
    html = generar_pagina_html()
    ruta.write_text(html, encoding="utf-8")
    url = ruta.resolve().as_uri()
    print(f"Página generada correctamente en: {ruta.resolve()}")
    print(f"URL local: {url}")


def obtener_resumen_estadistico():
    """Calcula resumen numérico general para incluir en el informe."""
    total_solicitudes = 0
    total_matriculados = 0
    total_graduados = 0
    total_abandono = 0
    conteo_abandono = 0
    mayor_crecimiento = None
    mayor_abandono = None

    for año in AÑOS:
        for carrera in CARRERAS:
            datos = DATOS_CARRERAS[año][carrera]
            total_solicitudes += datos["solicitudes"]
            total_matriculados += datos["matriculados"]
            total_graduados += datos["graduados"]
            total_abandono += datos["abandono"]
            conteo_abandono += 1
            if mayor_abandono is None or datos["abandono"] > mayor_abandono[1]:
                mayor_abandono = (carrera, datos["abandono"], año)
            if mayor_crecimiento is None or datos["matriculados"] > mayor_crecimiento[1]:
                mayor_crecimiento = (carrera, datos["matriculados"], año)

    promedio_abandono = total_abandono / conteo_abandono if conteo_abandono else 0
    return {
        "total_solicitudes": total_solicitudes,
        "total_matriculados": total_matriculados,
        "total_graduados": total_graduados,
        "promedio_abandono": promedio_abandono,
        "mayor_abandono": mayor_abandono,
        "mayor_matricula": mayor_crecimiento,
    }


def generar_resumen_adicional():
    """Genera un bloque HTML adicional con métricas resumidas."""
    resumen = obtener_resumen_estadistico()
    mayor_abandono = resumen["mayor_abandono"]
    mayor_matricula = resumen["mayor_matricula"]
    return """
        <section class=\"seccion\">
            <h2>Resumen numérico agregado</h2>
            <div class=\"tarjeta-grid\">
                <article class=\"tarjeta\">
                    <h3>Total de solicitudes</h3>
                    <p>{total_solicitudes} solicitudes registradas entre 2019 y 2023.</p>
                </article>
                <article class=\"tarjeta\">
                    <h3>Total de matriculados</h3>
                    <p>{total_matriculados} estudiantes inscritos en el mismo periodo.</p>
                </article>
                <article class=\"tarjeta\">
                    <h3>Total de graduados</h3>
                    <p>{total_graduados} estudiantes finalizaron su carrera en el periodo.</p>
                </article>
                <article class=\"tarjeta\">
                    <h3>Tasa promedio de abandono</h3>
                    <p>{promedio_abandono}</p>
                </article>
                <article class=\"tarjeta\">
                    <h3>Mayor matrícula en un año</h3>
                    <p>{mayor_matricula[0]} con {mayor_matricula[1]:,} matriculados en {mayor_matricula[2]}.</p>
                </article>
                <article class=\"tarjeta\">
                    <h3>Carrera con más abandono</h3>
                    <p>{mayor_abandono[0]} tuvo la tasa más alta de abandono ({mayor_abandono[1] * 100:.1f}%) en {mayor_abandono[2]}.</p>
                </article>
            </div>
        </section>
    """.format(
        total_solicitudes=formatear_numero(resumen["total_solicitudes"]),
        total_matriculados=formatear_numero(resumen["total_matriculados"]),
        total_graduados=formatear_numero(resumen["total_graduados"]),
        promedio_abandono=formatear_porcentaje(resumen["promedio_abandono"]),
        mayor_matricula=mayor_matricula,
        mayor_abandono=mayor_abandono,
    )


def generar_cohortes_por_ano():
    """Genera texto analítico sobre la evolución anual y cohortes de ingreso."""
    analisis = []
    for año in AÑOS:
        total_matricula_año = sum(DATOS_CARRERAS[año][carrera]["matriculados"] for carrera in CARRERAS)
        total_graduados_año = sum(DATOS_CARRERAS[año][carrera]["graduados"] for carrera in CARRERAS)
        promedio_abandono_año = sum(DATOS_CARRERAS[año][carrera]["abandono"] for carrera in CARRERAS) / len(CARRERAS)
        analisis.append(
            f"En {año}, hubo {formatear_numero(total_matricula_año)} estudiantes matriculados, "
            f"{formatear_numero(total_graduados_año)} graduados y una tasa promedio de abandono del {formatear_porcentaje(promedio_abandono_año)}."
        )
    return """
        <section class=\"seccion\">
            <h2>Evolución anual de cohortes</h2>
            <p>El análisis anual muestra cómo varió la matrícula total y el rendimiento académico a través de las cohortes de ingreso.</p>
            <div class=\"tarjeta-grid\">
                {bloques}
            </div>
        </section>
    """.format(bloques=''.join([f"<article class=\"tarjeta\"><h3>{AÑOS[i]}</h3><p>{texto}</p></article>" for i, texto in enumerate(analisis)]))


def generar_grafico_html():
    """Incluye bloques de código para gráficos estáticos basados en tablas y líneas de tendencia."""
    puntos_series = []
    for carrera in CARRERAS:
        puntos = [DATOS_CARRERAS[año][carrera]["matriculados"] for año in AÑOS]
        puntos_serie = {
            "carrera": carrera,
            "valores": puntos,
        }
        puntos_series.append(puntos_serie)
    filas = []
    for serie in puntos_series:
        filas.append(
            f"<tr><td>{serie['carrera']}</td>" + ''.join(f"<td>{formatear_numero(valor)}</td>" for valor in serie['valores']) + "</tr>"
        )
    return f"""
        <section class=\"seccion\">
            <h2>Comparación de matrícula por año</h2>
            <p>Los valores de matrícula por carrera permiten identificar el comportamiento de las principales disciplinas durante el periodo analizado.</p>
            <table>
                <thead>
                    <tr>
                        <th>Carrera</th>
                        <th>2019</th>
                        <th>2020</th>
                        <th>2021</th>
                        <th>2022</th>
                        <th>2023</th>
                    </tr>
                </thead>
                <tbody>
                    {filas}
                </tbody>
            </table>
        </section>
    """


def main():
    """Función principal que ejecuta la generación de la página y muestra resultados."""
    guardar_pagina()
    print("Resumen adicional:")
    resumen = obtener_resumen_estadistico()
    print(f"- Total de solicitudes: {formatear_numero(resumen['total_solicitudes'])}")
    print(f"- Total de matriculados: {formatear_numero(resumen['total_matriculados'])}")
    print(f"- Total de graduados: {formatear_numero(resumen['total_graduados'])}")
    print(f"- Abandono promedio: {formatear_porcentaje(resumen['promedio_abandono'])}")
    print(f"- Mayor matrícula: {resumen['mayor_matricula'][0]} ({formatear_numero(resumen['mayor_matricula'][1])} en {resumen['mayor_matricula'][2]})")
    print(f"- Carrera con mayor abandono: {resumen['mayor_abandono'][0]} ({formatear_porcentaje(resumen['mayor_abandono'][1])} en {resumen['mayor_abandono'][2]})")


if __name__ == "__main__":
    main()
