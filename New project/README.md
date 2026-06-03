# Evaluador de Trabajos Finales de Especialización

Aplicación web simple en Python con Streamlit para cargar datos de un Trabajo Final de Especialización, puntuar una rúbrica académica y generar una devolución automática orientativa.

## Requisitos

- Python 3.10 o superior
- Streamlit

## Instalación

```bash
pip install -r requirements.txt
```

## Ejecución

```bash
streamlit run app.py
```

Luego abra la URL local que muestra Streamlit, normalmente:

```text
http://localhost:8501
```

## Rúbrica incluida

Cada criterio se puntúa de 1 a 5:

- Pertinencia del problema
- Coherencia de objetivos
- Solidez del marco teórico
- Adecuación metodológica
- Análisis de resultados
- Calidad académica de la escritura
- Normas APA

La app calcula el puntaje total sobre 35, el porcentaje, el nivel de desempeño y una devolución automática por criterio.
