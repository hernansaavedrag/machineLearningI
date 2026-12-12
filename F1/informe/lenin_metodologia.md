# Fundamentación metodológica — Fase 1

Aporte de Lenin Morales Salas (rama `f1-lenin`). Apartados IV (C3), V (C4),
VII (C6) y XI (C13) del informe. La numeración de secciones, tablas y figuras
sigue la del documento maestro `F1/informe/MCDI504_F1_v01.docx`.

Las cifras provienen del archivo `data/raw/WA_Fn-UseC_-HR-Employee-Attrition.csv`
(1.470 × 35) y deben coincidir con las salidas del notebook `F1_Definicion.ipynb`.

---

## IV. Clasificación del tipo de aprendizaje

### 4.1. Criterio de decisión

El tipo de aprendizaje no se elige por preferencia, sino por la estructura del
problema y de los datos. El criterio central es si existe una variable de
respuesta observada para cada caso: cuando los datos contienen pares de
entrada y salida conocida (X, y), el algoritmo puede aprender una función que
relacione ambos, lo que define al aprendizaje supervisado (James et al., 2021;
Maidana, 2026). Luego, el tipo de la variable respuesta determina la tarea:
si es continua, corresponde a regresión; si es categórica, a clasificación
(Maidana, 2026; Scikit-learn developers, s. f.-a).

### 4.2. Evidencia del conjunto de datos

**Tabla 4.1.** Elementos que determinan el tipo de aprendizaje.

| Elemento | Evidencia en IBM HR Analytics | Consecuencia metodológica |
|---|---|---|
| Unidad de análisis | 1.470 trabajadores; `EmployeeNumber` es único por registro | Cada fila es un caso independiente que el modelo debe clasificar |
| Variable objetivo | `Attrition`, categórica con dos valores: *Yes* y *No* | La salida es una clase, no un valor numérico continuo |
| Disponibilidad de etiqueta | 1.470 de 1.470 registros etiquetados (0 nulos) | Es posible aprender de ejemplos con respuesta conocida |
| Distribución de clases | *No*: 1.233 (83,88 %); *Yes*: 237 (16,12 %); razón 5,2 : 1 | Clasificación binaria desbalanceada; condiciona métricas y partición |
| Predictores | 30 candidatos: 14 numéricos, 9 ordinales codificados como enteros y 7 categóricos nominales | Datos tabulares mixtos, que requieren codificación y escalamiento |
| Columnas sin información | `EmployeeCount` (siempre 1), `StandardHours` (siempre 80) y `Over18` (siempre *Y*) | Se excluyen: una constante no permite discriminar entre clases |
| Estructura temporal | Una observación por trabajador, sin fechas ni secuencia de acciones | Datos estáticos de corte transversal |

El recuento de predictores se obtiene restando de las 35 columnas la variable
objetivo, el identificador y las tres constantes. La tipología detallada se
presenta en el Anexo A1.

### 4.3. Decisión: aprendizaje supervisado de clasificación binaria

Con esta evidencia, el proyecto se clasifica como **aprendizaje supervisado de
clasificación binaria**. Formalmente, se busca aprender una función
*f*: X → {0, 1}, donde X es el vector de características de un trabajador y
la clase 1 representa `Attrition = Yes`, la clase positiva de interés.

Aunque el objetivo general habla de *estimar la probabilidad* de abandono, el
problema no es de regresión: la variable observada es una categoría, y la
probabilidad es una **salida del clasificador**, P(Attrition = Yes | X), que
la mayoría de los algoritmos de clasificación entrega junto con la clase
predicha (Géron, 2022; Scikit-learn developers, s. f.-a). Esa probabilidad
permite, en fases posteriores, ajustar el umbral de decisión según el costo
de no detectar a un trabajador que se retira.

### 4.4. Relación entre datos, objetivo y tipo de aprendizaje

**Tabla 4.2.** Coherencia entre problema, datos y enfoque.

| Componente | Definición en el proyecto | Implicancia para el enfoque |
|---|---|---|
| Pregunta analítica | ¿En qué medida las características permiten predecir la probabilidad de abandono? | Exige una salida evaluable contra un resultado real |
| Datos | 1.470 casos etiquetados, 30 predictores tabulares | Permiten aprender por ejemplos y validar con datos no vistos |
| Objetivo | Estimar la probabilidad de `Attrition = Yes` | Clasificador binario con salida probabilística |
| Desbalance | 16,12 % de clase positiva | La exactitud (*accuracy*) no basta: un modelo que siempre predice *No* alcanzaría 83,88 % sin detectar a ningún trabajador que se retira |

El desbalance **no cambia el tipo de aprendizaje**, pero sí la forma de
evaluarlo. Por eso se priorizarán *recall*, precisión, F1, ROC-AUC y curvas
de precisión-*recall*, junto con particiones y validación cruzada
estratificadas, que mantienen la proporción de clases en cada subconjunto
(Scikit-learn developers, s. f.-c).

**Supuesto declarado.** Se asume que los predictores describen al trabajador
antes de su eventual salida. Como el dataset no tiene dimensión temporal
(ver 3.6), en la Fase 2 se revisará si alguna variable puede contener
información posterior al egreso, lo que constituiría fuga de información.

---

## V. Relación entre Machine Learning y metodología KDD

### 5.1. El Machine Learning como etapa de un proceso mayor

El proceso KDD (*Knowledge Discovery in Databases*) describe el camino
completo desde los datos hasta el conocimiento útil, e integra la minería de
datos como una etapa dentro de un proceso iterativo e interactivo (Fayyad et
al., 1996). En este proyecto, el Machine Learning supervisado es el núcleo de
la etapa de minería de datos. Sin embargo, sus requisitos (variable objetivo
etiquetada, datos completos, variables numéricas en escala comparable y
evaluación sobre datos no vistos) orientan las decisiones de todas las demás
etapas. La Figura 5.1 resume esa relación.

**Figura 5.1.** Proceso KDD aplicado a la predicción de la rotación laboral.

![Diagrama KDD](../figuras/diagrama_kdd.png)

*Fuente:* elaboración propia a partir de Fayyad et al. (1996). El diagrama se
genera con `F1/figuras/crear_diagrama_kdd.py`.

### 5.2. Función del modelo en cada etapa

**Tabla 5.1.** Etapas KDD aplicadas al proyecto.

| Etapa KDD | Qué se hace en el proyecto | Función del modelo de ML | Fase |
|---|---|---|---|
| 1. Selección | Se elige IBM HR Analytics (1.470 × 35) y se define `Attrition` como objetivo. | Define qué datos se necesitan: una etiqueta para cada caso y predictores conocidos antes del egreso. | F1 |
| 2. Preprocesamiento | Se verifica la calidad (0 nulos, 0 duplicados) y se identifican el identificador y las 3 columnas constantes para su posterior exclusión. | Exige datos completos y consistentes; un identificador o una constante no aportan patrones generalizables. | F1–F2 |
| 3. Transformación | Se realiza una partición estratificada y se preparan las variables categóricas y numéricas. El escalamiento se aplica cuando corresponde y las transformaciones se ajustan solo con datos de entrenamiento. | Adapta las variables a lo que cada algoritmo admite (k-NN, SVM y redes son sensibles a la escala) y evita aprender de los datos de prueba. | F2 |
| 4. Minería de datos | Se entrenarán y compararán clasificadores supervisados de clasificación binaria, cuya selección definitiva se realizará en las fases posteriores. | Aprende patrones a partir de ejemplos etiquetados y, cuando corresponde, estima P(Attrition = Yes \| X). | F3 |
| 5. Interpretación y evaluación | Se evalúa con *recall*, precisión, F1, ROC-AUC, matriz de confusión y validación cruzada; se interpretan los factores asociados. | Sus aciertos, errores y variables influyentes se traducen en conocimiento para la gestión de personas. | F3–F4 |

Las fases indicadas corresponden a la planificación del proyecto y a las
unidades del programa del curso. En la Fase 1 solo se ejecutan la selección y
la parte diagnóstica del preprocesamiento; ninguna transformación ni
entrenamiento se aplica en esta fase.

### 5.3. Carácter iterativo

El proceso KDD no es lineal. Si la evaluación muestra, por ejemplo, un
*recall* insuficiente para la clase *Yes*, corresponde volver a etapas
anteriores: revisar la selección de variables, ajustar la transformación o
incorporar estrategias para el desbalance (Fayyad et al., 1996). La flecha de
retroalimentación de la Figura 5.1 representa ese retorno.

---

## VII. Comparación de enfoques

### 7.1. Tipos de aprendizaje

**Tabla 7.1.** Síntesis comparativa de los tipos de aprendizaje.

| Enfoque | Definición operativa | Ejemplo típico | Tipo de dato o señal |
|---|---|---|---|
| Supervisado | Aprende una función que asigna una salida conocida a cada entrada, a partir de pares (X, y) etiquetados. | Predecir si un trabajador dejará la empresa a partir de su historial. | Etiqueta observada para cada caso: clase (clasificación) o valor continuo (regresión). |
| No supervisado | Busca estructura en los datos sin una variable respuesta: grupos, dimensiones latentes o anomalías. | Segmentar a los trabajadores en perfiles según edad, ingreso y antigüedad. | Solo las características X; la señal es la similitud o la distancia entre casos. |
| Por refuerzo | Un agente aprende una política de acciones interactuando con un entorno y recibiendo recompensas a lo largo del tiempo. | Un sistema que aprende qué beneficio ofrecer en cada momento según la respuesta del trabajador. | Recompensa numérica, a menudo diferida, obtenida tras cada acción en una secuencia de estados. |

*Fuentes:* James et al. (2021); Maidana (2026); Scikit-learn developers
(s. f.-a, s. f.-b); Sutton y Barto (2018).

### 7.2. Comparación aplicada al proyecto

**Tabla 7.2.** Evaluación de cada enfoque frente a los datos y al objetivo.

| Criterio | Supervisado | No supervisado | Por refuerzo |
|---|---|---|---|
| ¿Usa la etiqueta `Attrition` disponible? | Sí, es su insumo central | No, la ignoraría | No aplica: requiere recompensas, no etiquetas |
| ¿Responde la pregunta analítica (predecir la probabilidad de abandono)? | Sí, de forma directa | No; describe grupos, sin predecir el egreso | No; aprende acciones, no predicciones |
| ¿Es compatible con datos estáticos y de corte transversal? | Sí | Sí | No: necesita un entorno, acciones y secuencias de estados |
| ¿Permite una evaluación objetiva? | Sí, comparando la predicción con el valor real en datos de prueba | Parcial: no hay respuesta correcta con la cual comparar | Exige simular o intervenir el entorno |
| Decisión | **Seleccionado** | Descartado como enfoque principal; posible apoyo exploratorio | Descartado |

### 7.3. Justificación del descarte

**Aprendizaje no supervisado.** Se descarta como enfoque principal porque
desaprovecharía la etiqueta disponible para los 1.470 trabajadores y no
permite responder a la pregunta analítica: un agrupamiento entrega perfiles,
pero no estima la probabilidad de que un trabajador se retire ni puede
validarse contra el resultado observado (James et al., 2021). Esto no impide
que una técnica no supervisada, como un análisis de agrupamiento, se use más
adelante con fines exploratorios para describir perfiles de trabajadores.

**Aprendizaje por refuerzo.** Se descarta porque sus condiciones no se
cumplen en los datos. Este enfoque requiere un agente que tome acciones, un
entorno que responda y una señal de recompensa a lo largo del tiempo (Sutton
y Barto, 2018). El dataset contiene una sola observación por trabajador, sin
secuencia temporal ni registro de acciones de la organización y sus efectos,
por lo que no existe la interacción de la cual aprende este enfoque.

**Conclusión.** El aprendizaje supervisado de clasificación binaria es el
único de los tres enfoques que usa la información disponible, responde a la
pregunta analítica y permite una evaluación objetiva y reproducible del
desempeño, coherente con los objetivos específicos 2 y 5.

---

## XI. Anexos

### Propuesta de anexos (coordinación del equipo)

| Anexo | Contenido | Archivo o fuente | Responsable | Apartado vinculado |
|---|---|---|---|---|
| A1 | Tipología de variables (Tabla A1) | Este documento y salida del notebook | Lenin / Rodrigo | IV |
| A2 | Distribución de la variable objetivo (gráfico de barras Yes/No) | Notebook F1, figura generada | Rodrigo | III, IV |
| A3 | Verificación de calidad: dimensiones, nulos, duplicados y constantes | Notebook F1, tabla de salida | Rodrigo | II, IV |
| A4 | Diagrama KDD en tamaño completo | `F1/figuras/diagrama_kdd.png` | Lenin | V |
| A5 | Matriz de decisiones metodológicas | `docs/decisiones_f1.md` | Hernán | VIII |
| A6 | Matriz de trazabilidad (criterio, evidencia, responsable) | `docs/trazabilidad_f1.md` | Hernán | VIII |

Para la integración, cada anexo debe citarse en el cuerpo del informe
(por ejemplo, "ver Anexo A2") y sus cifras deben coincidir con las salidas del
notebook.

### Tabla A1. Tipología de variables del dataset

| Rol | Tipo | n | Variables |
|---|---|---:|---|
| Objetivo | Categórica binaria | 1 | Attrition |
| Identificador (excluido) | Entero único | 1 | EmployeeNumber |
| Constantes (excluidas) | Sin variación | 3 | EmployeeCount, Over18, StandardHours |
| Predictor | Numérico | 14 | Age, DailyRate, DistanceFromHome, HourlyRate, MonthlyIncome, MonthlyRate, NumCompaniesWorked, PercentSalaryHike, TotalWorkingYears, TrainingTimesLastYear, YearsAtCompany, YearsInCurrentRole, YearsSinceLastPromotion, YearsWithCurrManager |
| Predictor | Ordinal codificado como entero | 9 | Education, EnvironmentSatisfaction, JobInvolvement, JobLevel, JobSatisfaction, PerformanceRating, RelationshipSatisfaction, StockOptionLevel, WorkLifeBalance |
| Predictor | Categórico nominal | 7 | BusinessTravel, Department, EducationField, Gender, JobRole, MaritalStatus, OverTime |
| **Total** | | **35** | |

---

## Fuentes consultadas (para la sección X, a cargo de Rodrigo)

| Tipo exigido | Referencia APA 7 |
|---|---|
| Material docente | Maidana, J. P. (2026). *Fundamentos de aprendizaje supervisado* [Apunte]. Universidad Andrés Bello. |
| Material docente (bibliografía del programa) | James, G., Witten, D., Hastie, T., & Tibshirani, R. (2021). *An introduction to statistical learning: With applications in R* (2.ª ed.). Springer. https://doi.org/10.1007/978-1-0716-1418-1 |
| Material docente (bibliografía del programa) | Géron, A. (2022). *Hands-on machine learning with Scikit-Learn, Keras, and TensorFlow* (3.ª ed.). O'Reilly Media. |
| Documentación técnica oficial | Scikit-learn developers. (s. f.-a). *Supervised learning*. Scikit-learn. https://scikit-learn.org/stable/supervised_learning.html |
| Documentación técnica oficial | Scikit-learn developers. (s. f.-b). *Unsupervised learning*. Scikit-learn. https://scikit-learn.org/stable/unsupervised_learning.html |
| Documentación técnica oficial | Scikit-learn developers. (s. f.-c). *Metrics and scoring: Quantifying the quality of predictions*. Scikit-learn. https://scikit-learn.org/stable/modules/model_evaluation.html |
| Académica | Fayyad, U., Piatetsky-Shapiro, G., & Smyth, P. (1996). From data mining to knowledge discovery in databases. *AI Magazine, 17*(3), 37–54. https://doi.org/10.1609/aimag.v17i3.1230 |
| Académica | Sutton, R. S., & Barto, A. G. (2018). *Reinforcement learning: An introduction* (2.ª ed.). MIT Press. |

El programa del curso cita a Géron con año 2019 y 2.ª edición de 2022; para el
informe se recomienda unificar la edición efectivamente consultada.


### Nota de integración metodológica

La distribución de las actividades entre las fases
F2, F3 y F4 es preliminar y podrá ajustarse según
las instrucciones académicas correspondientes.

En F1 se identificaron tres variables constantes,
un identificador y 30 predictores candidatos,
sin eliminar columnas del dataset original ni
entrenar modelos predictivos.
