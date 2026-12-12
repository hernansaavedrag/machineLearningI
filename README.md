# Machine Learning I - MCDI504

## Magíster en Ciencia de Datos e Inteligencia Artificial

Universidad Andrés Bello (UNAB) - 2026

- **Docente:** David Ruete.
- **Grupo:** 1.
- **Evaluación:** Sumativa 1 - Fase 1.
- **Fecha de entrega:** 13 de diciembre de 2026.

## Proyecto

### Predicción de la rotación laboral mediante Machine Learning supervisado y metodología KDD

El proyecto busca desarrollar un enfoque predictivo que permita
estimar la probabilidad de abandono laboral de un trabajador,
considerando sus características demográficas, laborales y
organizacionales.

## Integrantes

| Integrante | Responsabilidad principal |
|---|---|
| Hernán Saavedra | Definición, documentación e integración |
| Lenin Morales | Fundamentación metodológica y KDD |
| Rodrigo Gómez | Notebook, conclusiones y referencias |

## Estado del proyecto

| Fase | Descripción | Estado |
|---|---|---|
| F1 | Definición y orientación de la situación | Completada |
| F2 | Preprocesamiento y preparación de datos | Pendiente |
| F3 | Modelamiento y evaluación | Pendiente |
| F4 | Interpretación y cierre | Pendiente |

La planificación de las fases posteriores es preliminar y
se ajustará a las instrucciones académicas del curso.

## Entregables de la Fase 1

| Documento | Acceso |
|---|---|
| Informe académico PDF | [Ver informe](F1/informe/MCDI504_S1_1_GRUPO1.pdf) |
| Informe editable Word | [Descargar Word](F1/informe/MCDI504_S1_1_GRUPO1.docx) |
| Notebook ejecutado | [Ver notebook](F1/F1_Definicion.ipynb) |
| Diagrama KDD | [Ver diagrama](F1/figuras/diagrama_kdd.png) |
| Matriz de trazabilidad | [Ver trazabilidad](docs/trazabilidad_f1.md) |
| Decisiones metodológicas | [Ver decisiones](docs/decisiones_f1.md) |
| Bitácora del proyecto | [Ver bitácora](docs/bitacora.md) |
| Referencias bibliográficas | [Ver referencias](F1/informe/referencias.md) |

## Pregunta analítica

¿En qué medida las características demográficas, laborales y
organizacionales disponibles en el conjunto de datos IBM HR
Analytics permiten predecir la probabilidad de abandono laboral
de un trabajador mediante técnicas de aprendizaje supervisado
de clasificación binaria?

## Objetivo general

Desarrollar un enfoque predictivo basado en técnicas de Machine
Learning supervisado de clasificación binaria, utilizando la
metodología KDD, para estimar la probabilidad de abandono laboral
a partir de las características demográficas, laborales y
organizacionales disponibles en el conjunto de datos IBM HR Analytics.

## Dataset

IBM HR Analytics Employee Attrition & Performance.

[Fuente del conjunto de datos - Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset)

| Indicador | Resultado |
|---|---:|
| Registros | 1.470 |
| Variables originales | 35 |
| Valores nulos | 0 |
| Registros duplicados | 0 |
| Variables constantes | 3 |
| Identificadores | 1 |
| Predictores candidatos | 30 |
| Variable objetivo | Attrition |
| Tipo de aprendizaje | Supervisado |
| Tipo de problema | Clasificación binaria |

### Distribución de la variable objetivo

| Clase | Frecuencia | Porcentaje |
|---|---:|---:|
| No | 1.233 | 83,88 % |
| Yes | 237 | 16,12 % |
| Total | 1.470 | 100 % |

La distribución evidencia un desbalance de clases de
aproximadamente 5,2:1.

Una regla que predijera siempre la clase mayoritaria alcanzaría
una exactitud del 83,88 %, sin detectar ningún caso de abandono.

Este valor corresponde a una referencia descriptiva y no al
resultado de un modelo entrenado.

## Metodología KDD

El proyecto utiliza Knowledge Discovery in Databases (KDD)
como marco metodológico.

![Diagrama KDD](F1/figuras/diagrama_kdd.png)

| Etapa KDD | Fase prevista |
|---|---|
| Selección de datos | F1 |
| Preprocesamiento | F1-F2 |
| Transformación | F2 |
| Minería de datos | F3 |
| Interpretación y evaluación | F3-F4 |

Durante la Fase 1 se realizó la definición del problema,
la caracterización inicial del conjunto de datos y la
justificación del enfoque metodológico.

No se entrenaron modelos predictivos durante esta fase.

## Resultados de la Fase 1

- Problema analítico definido.
- Objetivos generales y específicos establecidos.
- Aprendizaje supervisado de clasificación binaria justificado.
- Metodología KDD documentada.
- Comparación de los tres paradigmas de aprendizaje.
- Notebook integrado y ejecutado correctamente.
- 18 celdas, 7 de código y cero errores de ejecución.
- 22 decisiones metodológicas documentadas.
- 11 referencias bibliográficas.
- 6 anexos técnicos.
- Informe académico definitivo de 17 páginas.
- Cobertura documental de los 13 criterios de la rúbrica.

## Estructura del repositorio

- data/raw: datos originales.
- data/processed: datos procesados.
- F1: definición y justificación metodológica.
- F1/informe: informe definitivo y aportes individuales.
- F1/figuras: diagramas y visualizaciones.
- F1/resultados: resultados técnicos.
- F2: segunda fase.
- F3: tercera fase.
- F4: cuarta fase.
- docs: documentación y trazabilidad.
- requirements.txt: dependencias del proyecto.

## Tecnologías

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Git y GitHub

Scikit-learn se contempla principalmente para las fases
posteriores de modelamiento y evaluación.

## Reproducibilidad

### 1. Clonar el repositorio

    git clone https://github.com/hernansaavedrag/machineLearningI.git
    cd machineLearningI

### 2. Crear el entorno virtual

    python -m venv .venv

### 3. Activar el entorno virtual

Windows con Git Bash:

    source .venv/Scripts/activate

Linux o macOS:

    source .venv/bin/activate

### 4. Instalar las dependencias

    python -m pip install -r requirements.txt

### 5. Descargar el conjunto de datos

Seguir las instrucciones disponibles en:

[Documentación del dataset](data/README.md)

El archivo CSV original no se distribuye en el repositorio
mientras no se confirmen sus condiciones de redistribución.

### 6. Ejecutar el notebook

    python -m jupyter lab

Abrir el archivo:

    F1/F1_Definicion.ipynb

Ejecutar todas las celdas utilizando el entorno virtual
del proyecto.

## Trabajo colaborativo

El proyecto utiliza ramas individuales y Pull Requests
para garantizar la trazabilidad de las contribuciones.

| Rama | Propósito |
|---|---|
| main | Rama principal |
| f1-hernan | Definición y documentación |
| f1-lenin | Fundamentación metodológica |
| f1-rodrigo | Notebook y referencias |
| f1-integracion | Consolidación de la Fase 1 |

### Pull Requests de los integrantes

- [PR #1 - Hernán Saavedra](https://github.com/hernansaavedrag/machineLearningI/pull/1)
- [PR #2 - Lenin Morales](https://github.com/hernansaavedrag/machineLearningI/pull/2)
- [PR #3 - Rodrigo Gómez](https://github.com/hernansaavedrag/machineLearningI/pull/3)

## Limitaciones

- El conjunto de datos contiene información ficticia.
- Existe un desbalance en la variable objetivo.
- No se dispone de una dimensión temporal explícita.
- Los resultados predictivos no demostrarán causalidad.
- El proyecto tiene fines académicos y metodológicos.
- No se contempla una implementación productiva.

## Referencias

Las referencias bibliográficas se encuentran documentadas
en formato APA 7 en el informe académico y en:

[Referencias bibliográficas](F1/informe/referencias.md)

---

Universidad Andrés Bello - UNAB

Magíster en Ciencia de Datos e Inteligencia Artificial

Machine Learning I - MCDI504

Grupo 1 - 2026
