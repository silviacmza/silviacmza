import streamlit as st


CRITERIA = [
    "Pertinencia del problema",
    "Coherencia de objetivos",
    "Solidez del marco teórico",
    "Adecuación metodológica",
    "Análisis de resultados",
    "Calidad académica de la escritura",
    "Normas APA",
]


LEVELS = [
    (31, "Excelente", "El trabajo evidencia un desarrollo académico sólido, coherente y bien fundamentado."),
    (24, "Muy bueno", "El trabajo cumple ampliamente con los requisitos, con aspectos puntuales para fortalecer."),
    (17, "Satisfactorio", "El trabajo alcanza un nivel aceptable, aunque requiere mejoras relevantes en algunos componentes."),
    (10, "En proceso", "El trabajo presenta avances, pero necesita revisión sustantiva para consolidar su calidad académica."),
    (0, "Insuficiente", "El trabajo requiere una reformulación importante antes de ser aprobado."),
]


def get_performance_level(total_score: int) -> tuple[str, str]:
    for minimum_score, level, description in LEVELS:
        if total_score >= minimum_score:
            return level, description
    return "Insuficiente", "El trabajo requiere una reformulación importante antes de ser aprobado."


def criterion_feedback(criterion: str, score: int) -> str:
    if score >= 5:
        return f"- {criterion}: desempeño destacado; se recomienda conservar este nivel de desarrollo."
    if score == 4:
        return f"- {criterion}: buen nivel; puede fortalecerse con ajustes menores y mayor precisión."
    if score == 3:
        return f"- {criterion}: nivel adecuado, aunque conviene revisar consistencia, profundidad o fundamentación."
    if score == 2:
        return f"- {criterion}: requiere mejoras importantes para alcanzar un estándar académico suficiente."
    return f"- {criterion}: necesita revisión prioritaria y una reformulación clara."


def build_feedback(scores: dict[str, int], total_score: int, level: str, level_description: str) -> str:
    lowest_criteria = [criterion for criterion, score in scores.items() if score <= 2]
    highest_criteria = [criterion for criterion, score in scores.items() if score >= 4]

    feedback = [
        f"Nivel de desempeño: {level}",
        level_description,
        "",
        "Devolución por criterio:",
        *[criterion_feedback(criterion, score) for criterion, score in scores.items()],
        "",
        f"Puntaje total: {total_score} de 35.",
    ]

    if highest_criteria:
        feedback.extend(
            [
                "",
                "Fortalezas principales:",
                "- " + ", ".join(highest_criteria) + ".",
            ]
        )

    if lowest_criteria:
        feedback.extend(
            [
                "",
                "Aspectos prioritarios a mejorar:",
                "- " + ", ".join(lowest_criteria) + ".",
            ]
        )
    else:
        feedback.extend(
            [
                "",
                "Recomendación general:",
                "- Revisar detalles de estilo, precisión conceptual y consistencia formal antes de la entrega final.",
            ]
        )

    return "\n".join(feedback)


st.set_page_config(
    page_title="Evaluador de Trabajos Finales",
    page_icon="📘",
    layout="wide",
)

st.title("Evaluador de Trabajos Finales de Especialización")
st.write(
    "Cargue los datos del trabajo, puntúe la rúbrica de 1 a 5 y genere una devolución automática orientativa."
)

with st.form("evaluation_form"):
    st.header("Datos del estudiante y del trabajo")
    col_student, col_title = st.columns(2)
    with col_student:
        student_name = st.text_input("Nombre del estudiante")
    with col_title:
        work_title = st.text_input("Título del trabajo")

    st.subheader("Componentes del Trabajo Final")
    summary = st.text_area("Resumen", height=100)
    problem = st.text_area("Problema", height=100)
    objectives = st.text_area("Objetivos", height=100)
    theoretical_framework = st.text_area("Marco teórico", height=120)
    methodology = st.text_area("Metodología", height=120)
    results = st.text_area("Resultados", height=120)
    conclusions = st.text_area("Conclusiones", height=120)
    references = st.text_area("Referencias", height=120)

    st.header("Rúbrica de evaluación")
    st.caption("1 = insuficiente, 2 = bajo, 3 = adecuado, 4 = muy bueno, 5 = excelente.")

    scores = {}
    rubric_columns = st.columns(2)
    for index, criterion in enumerate(CRITERIA):
        with rubric_columns[index % 2]:
            scores[criterion] = st.slider(criterion, min_value=1, max_value=5, value=3)

    submitted = st.form_submit_button("Calcular evaluación")

if submitted:
    total_score = sum(scores.values())
    max_score = len(CRITERIA) * 5
    percentage = total_score / max_score
    level, level_description = get_performance_level(total_score)
    feedback = build_feedback(scores, total_score, level, level_description)

    st.header("Resultado de la evaluación")

    metric_col_1, metric_col_2, metric_col_3 = st.columns(3)
    metric_col_1.metric("Puntaje total", f"{total_score}/{max_score}")
    metric_col_2.metric("Porcentaje", f"{percentage:.0%}")
    metric_col_3.metric("Nivel", level)

    st.subheader("Síntesis del trabajo")
    st.write(f"**Estudiante:** {student_name or 'No informado'}")
    st.write(f"**Título:** {work_title or 'No informado'}")

    with st.expander("Ver componentes cargados"):
        st.markdown("**Resumen**")
        st.write(summary or "No informado.")
        st.markdown("**Problema**")
        st.write(problem or "No informado.")
        st.markdown("**Objetivos**")
        st.write(objectives or "No informado.")
        st.markdown("**Marco teórico**")
        st.write(theoretical_framework or "No informado.")
        st.markdown("**Metodología**")
        st.write(methodology or "No informado.")
        st.markdown("**Resultados**")
        st.write(results or "No informado.")
        st.markdown("**Conclusiones**")
        st.write(conclusions or "No informado.")
        st.markdown("**Referencias**")
        st.write(references or "No informado.")

    st.subheader("Devolución automática orientativa")
    st.text_area("Texto de devolución", feedback, height=360)

    st.download_button(
        "Descargar devolución en TXT",
        data=feedback,
        file_name="devolucion_trabajo_final.txt",
        mime="text/plain",
    )
