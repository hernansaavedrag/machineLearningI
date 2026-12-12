# Conclusiones — Fase 1 (F1): Definición y Justificación Metodológica

## 1. Síntesis de las decisiones metodológicas

En esta primera fase del proyecto se definieron las bases analíticas y metodológicas para abordar la predicción de la rotación laboral (`Attrition`) utilizando el conjunto de datos *IBM HR Analytics Employee Attrition & Performance* (`1.470` registros y `35` variables):

- **Selección del paradigma de aprendizaje:** Dada la disponibilidad de etiquetas históricas explícitas en `Attrition` (`Yes` / `No`), el problema se enmarca en **aprendizaje supervisado de clasificación binaria**, a diferencia del aprendizaje no supervisado (orientado a descubrir agrupamientos o patrones sin etiqueta objetivo) o del aprendizaje por refuerzo (basado en interacción secuencial agente–entorno mediante recompensas).
- **Alcance acotado de la Fase 1:** La fase se concentró en la definición del problema, la caracterización estructural del dataset (verificando `0` valores nulos y `0` filas duplicadas), la inspección inicial de `Attrition` y la identificación del desbalance de clases (`83,88%` `No` frente a `16,12%` `Yes`). De manera deliberada, **no se entrenaron modelos predictivos en F1**, resguardando el rigor metodológico previo a la depuración y transformación de variables.
- **Trazabilidad y reproducibilidad:** Se estructuró el trabajo mediante notebooks reproducibles en JupyterLab, control de versiones en Git/GitHub y documentación técnica asociada a la fase.

## 2. Relación del enfoque seleccionado con la metodología KDD

La metodología **KDD (*Knowledge Discovery in Databases*)** organiza el descubrimiento de conocimiento útil en un proceso estructurado en el que el **Machine Learning** actúa como herramienta analítica dentro de la etapa de minería de datos, y no como un paso aislado:

1. **Selección de datos (F1):** Corresponde a la delimitación del dataset (`WA_Fn-UseC_-HR-Employee-Attrition.csv`), la identificación de `Attrition` como variable objetivo y la caracterización inicial de dimensiones, integridad y distribución de clases.
2. **Preprocesamiento de datos (F1–F2):** Comprende el diagnóstico inicial realizado en F1 y posteriormente la inspección detallada de variables y calidad de datos (incluyendo variables constantes o identificadoras como `EmployeeCount`, `StandardHours`, `Over18` y `EmployeeNumber`) y el análisis de valores extremos antes de modelar.
3. **Transformación de datos (F2):** Abarcará la codificación de atributos categóricos, el tratamiento de escalas y la definición de estrategias frente al desbalance de clases cuidando evitar *data leakage*.
4. **Minería de datos (F3):** Corresponderá a la aplicación y ajuste de algoritmos de clasificación binaria sobre los datos preparados.
5. **Interpretación y evaluación (F3–F4):** Involucrará evaluar la validez y utilidad de los patrones y métricas obtenidas, traduciéndolos en hallazgos comprensibles y condicionados a las limitaciones del contexto.

## 3. Proyección del trabajo para las siguientes fases

- **Fase 2 (Preprocesamiento y preparación inicial):** Realizar el análisis exploratorio más profundo por variable, depurar columnas sin variabilidad o puramente identificadoras, definir la estrategia de transformación de variables numéricas y categóricas y establecer la partición estratificada de entrenamiento y prueba.
- **Fase 3 (Modelamiento y evaluación):** Entrenar y comparar modelos supervisados de clasificación binaria bajo validación cruzada estratificada, incorporando manejo del desbalance de clases y evaluando con métricas adecuadas para clases desbalanceadas (como PR-AUC, ROC-AUC, Recall, Precision y F1-score sobre `Attrition = Yes`).
- **Fase 4 (Interpretación, síntesis y cierre):** Analizar los factores más asociados a la predicción de rotación, consolidar los resultados comparativos y documentar las conclusiones finales y recomendaciones metodológicas.

## 4. Limitaciones del dataset

- **Datos ficticios:** El dataset fue generado artificialmente por científicos de datos de IBM, por lo que los hallazgos tienen fines académicos y metodológicos y **no pueden generalizarse directamente a organizaciones reales**.
- **Desbalance de clases:** La clase `Yes` representa solo el `16,12%` (`237` de `1.470` registros) frente al `83,88%` (`1.233` registros) de `No`, lo que exige métricas y estrategias de modelamiento específicas.
- **Ausencia de inferencia causal:** Un modelo predictivo correlacional/clasificador sobre estos datos no demuestra causalidad directa entre las características de un trabajador y su renuncia o salida.
- **Falta de dimensión temporal explícita:** Al tratarse de una instantánea tabular sin horizonte temporal definido de predicción ni seguimiento longitudinal de eventos, no permite validar prospectivamente cuándo ocurrirá una eventual rotación.
- **Alcance académico:** El proyecto no contempla la puesta en producción de un sistema real de gestión de personas.

## 5. Síntesis final de la Fase 1

La ejecución reproducible del notebook permitió
confirmar la estructura de 1.470 registros y 35
variables, sin valores nulos ni registros duplicados.

Se identificaron tres variables constantes
(EmployeeCount, StandardHours y Over18),
un identificador individual (EmployeeNumber),
la variable objetivo Attrition y 30 predictores
candidatos.

Estos resultados respaldan la pertinencia
metodológica del aprendizaje supervisado de
clasificación binaria y permiten establecer
las bases para las siguientes etapas de KDD.

La exactitud de una regla que predijera siempre
la clase mayoritaria sería de 83,88 %, lo que
justifica considerar métricas adicionales
sensibles al desbalance.

En esta fase no se ha entrenado ningún modelo,
por lo que todavía no es posible establecer
su capacidad predictiva ni identificar un
algoritmo de mejor desempeño.

La planificación de las fases posteriores
es preliminar y se ajustará a las instrucciones
académicas del curso.
