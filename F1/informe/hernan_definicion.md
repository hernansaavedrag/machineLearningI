# Predicción de la rotación laboral mediante técnicas
# de Machine Learning supervisado y metodología KDD

## II. Introducción y contextualización

La rotación laboral constituye un desafío para las
organizaciones, debido a sus potenciales efectos sobre
la continuidad operacional, la productividad, la
retención del conocimiento y los costos asociados a
los procesos de selección, contratación y capacitación
de nuevos trabajadores.

En este contexto, la ciencia de datos y el aprendizaje
automático ofrecen herramientas para identificar patrones
en la información organizacional y desarrollar modelos
predictivos que contribuyan a la toma de decisiones
en la gestión de personas.

El presente proyecto propone abordar la predicción de
la rotación laboral mediante técnicas de Machine Learning,
utilizando el conjunto de datos IBM HR Analytics Employee
Attrition & Performance, compuesto por 1.470 registros
y 35 variables que representan características
demográficas, laborales y organizacionales de trabajadores
ficticios.

La variable objetivo corresponde a Attrition, que identifica
si un trabajador ha abandonado o no la organización.
Su naturaleza categórica binaria y la disponibilidad
de observaciones etiquetadas permiten orientar el
problema hacia un enfoque de aprendizaje supervisado
de clasificación.

La validación inicial del conjunto de datos permitió
constatar la ausencia de valores nulos y registros
duplicados. Asimismo, se identificó un desbalance de
clases, donde el 83,88 % de los registros corresponde
a trabajadores que no abandonaron la organización y
el 16,12 % a trabajadores que sí lo hicieron.

El proyecto se desarrollará bajo la metodología Knowledge
Discovery in Databases (KDD), considerando las etapas de
selección, preprocesamiento, transformación, minería de
datos e interpretación del conocimiento.

En esta primera fase se delimitará el problema analítico,
se establecerán los objetivos y se justificará el enfoque
metodológico seleccionado, sin realizar todavía el
entrenamiento de modelos predictivos.

Finalmente, dado el carácter ficticio del conjunto de
datos, los resultados tendrán un alcance académico y
metodológico, sin pretender representar directamente
el comportamiento de trabajadores de organizaciones reales.

## III. Definición de la problemática y objetivos del proyecto

### 3.1. Definición de la problemática

La identificación oportuna de trabajadores con potencial
riesgo de abandono constituye un desafío para la gestión
de personas en las organizaciones.

La disponibilidad de información demográfica, laboral
y organizacional permite explorar relaciones entre
las características de los trabajadores y su permanencia
en una organización.

Sin embargo, disponer de estos datos no garantiza que
las organizaciones puedan identificar adecuadamente
los patrones asociados a la rotación laboral.

El problema analítico consiste en determinar si las
características disponibles en el conjunto de datos
IBM HR Analytics permiten desarrollar un modelo capaz
de estimar la probabilidad de abandono laboral.

Para abordar esta problemática, se propone un enfoque
de aprendizaje supervisado de clasificación binaria,
utilizando Attrition como variable objetivo, cuyos
valores posibles son Yes y No.

Adicionalmente, el desbalance observado entre ambas
clases representa un desafío metodológico que deberá
considerarse durante las etapas posteriores de
preparación, entrenamiento y evaluación de modelos.

### 3.2. Pregunta analítica

¿En qué medida las características demográficas,
laborales y organizacionales disponibles en el conjunto
de datos IBM HR Analytics permiten predecir la
probabilidad de abandono laboral de un trabajador
mediante técnicas de aprendizaje supervisado de
clasificación binaria?

### 3.3. Objetivo general

Desarrollar un enfoque predictivo basado en técnicas
de Machine Learning supervisado de clasificación
binaria, utilizando la metodología KDD, para estimar
la probabilidad de abandono laboral a partir de las
características demográficas, laborales y
organizacionales disponibles en el conjunto de datos
IBM HR Analytics.

### 3.4. Objetivos específicos

1. Caracterizar el conjunto de datos, identificando
   sus dimensiones, tipos de variables, calidad de
   los registros y distribución de la variable objetivo.

2. Justificar la selección del aprendizaje supervisado
   de clasificación binaria, considerando la naturaleza
   del problema, los datos disponibles y el objetivo
   analítico.

3. Definir un flujo de trabajo basado en la metodología
   KDD que permita organizar las etapas de selección,
   preprocesamiento, transformación, minería de datos
   e interpretación.

4. Identificar los principales desafíos metodológicos
   asociados a la calidad de los datos, la selección
   de variables y el desbalance de clases.

5. Establecer una estrategia para el posterior
   entrenamiento, comparación y evaluación de modelos
   de clasificación mediante métricas apropiadas
   para conjuntos de datos desbalanceados.

6. Garantizar la reproducibilidad y trazabilidad del
   proceso mediante notebooks, documentación técnica
   y control de versiones en GitHub.

### 3.5. Alcance del proyecto

El proyecto considera el análisis de un conjunto de
datos estructurados compuesto por 1.470 observaciones
y 35 variables, incluyendo la variable objetivo
Attrition.

La unidad de análisis corresponde a cada trabajador
representado en el conjunto de datos.

El alcance comprende la definición del problema,
la caracterización de los datos, la preparación de
variables, el desarrollo posterior de modelos
predictivos y la evaluación de sus resultados,
siguiendo las etapas de la metodología KDD.

En la Fase 1, el trabajo se limita a la definición
analítica del problema, la caracterización inicial
de los datos, la selección del tipo de aprendizaje
y la justificación de las decisiones metodológicas.

El entrenamiento, ajuste y evaluación de modelos
predictivos se realizará en las fases posteriores.

### 3.6. Limitaciones del proyecto

- El conjunto de datos corresponde a información
  ficticia, por lo que los resultados no pueden
  generalizarse directamente a organizaciones reales.

- Existe un desbalance de clases en la variable
  objetivo, con un 83,88 % de registros No y un
  16,12 % de registros Yes.

- La información disponible no permite establecer
  relaciones causales entre las características
  individuales y el abandono laboral.

- La ausencia de una dimensión temporal explícita
  impide establecer un horizonte de predicción
  específico y validar prospectivamente el abandono.

- Los resultados dependerán de las variables
  disponibles, su representatividad y las decisiones
  metodológicas adoptadas.

- El proyecto tiene un propósito académico y no
  contempla la implementación de un sistema
  productivo de gestión de personas.
