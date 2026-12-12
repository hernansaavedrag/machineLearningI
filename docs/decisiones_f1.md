# Matriz de decisiones metodológicas - Fase 1

| ID | Decisión | Justificación | Evidencia |
|---|---|---|---|
| D01 | Seleccionar IBM HR Analytics | Disponibilidad de datos estructurados y etiquetados | data/README.md |
| D02 | Seleccionar Attrition como variable objetivo | Representa la condición de abandono laboral | Notebook F1 |
| D03 | Utilizar aprendizaje supervisado | Disponibilidad de observaciones etiquetadas | Informe F1 |
| D04 | Definir clasificación binaria | La variable objetivo presenta dos categorías: Yes y No | Informe F1 |
| D05 | Utilizar metodología KDD | Organiza las etapas del descubrimiento de conocimiento | Diagrama KDD |
| D06 | Conservar el dataset original | Garantiza la integridad y trazabilidad de los datos | data/raw/ |
| D07 | Validar nulos y duplicados | Permite caracterizar inicialmente la calidad de los datos | Notebook F1 |
| D08 | Considerar el desbalance de clases | La clase minoritaria representa el 16,12 % | Notebook F1 |
| D09 | Posponer el entrenamiento de modelos | La Fase 1 corresponde a la definición metodológica | Informe F1 |
| D10 | Utilizar GitHub | Facilita el control de versiones y trabajo colaborativo | Repositorio |
| D11 | Utilizar ramas individuales | Permite identificar las contribuciones de cada integrante | GitHub |
| D12 | Configurar un entorno virtual | Favorece la reproducibilidad técnica | requirements.txt |
| D13 | Documentar la fuente del dataset | Facilita su recuperación y reconoce su procedencia | data/README.md |
| D14 | Limitar el alcance a fines académicos | El conjunto de datos corresponde a información ficticia | Informe F1 |
| D15 | Mantener el CSV fuera del repositorio por ahora | Pendiente de revisión completa de las condiciones de redistribución | .gitignore |

## Decisiones de integración

### D16. Unificación de objetivos

Se establece una única pregunta analítica y un objetivo
general común para el informe y el notebook, diferenciando
los objetivos del proyecto de los objetivos operativos de F1.

### D17. Predictores candidatos

Se identifican 30 predictores candidatos, tres variables
constantes, un identificador y una variable objetivo.
La selección definitiva se realizará posteriormente.

### D18. Prevención de fuga de datos

Las transformaciones y estrategias de remuestreo deberán
ajustarse exclusivamente utilizando datos de entrenamiento.

### D19. Distribución metodológica KDD

Se establece preliminarmente la siguiente distribución:

- Selección: F1.
- Preprocesamiento: F1-F2.
- Transformación: F2.
- Minería de datos: F3.
- Interpretación y evaluación: F3-F4.

Esta distribución podrá ajustarse a las instrucciones
académicas de las siguientes fases.

### D20. Selección de algoritmos

No se establece todavía un algoritmo definitivo.
Su selección, entrenamiento y comparación se realizarán
en las fases posteriores.

### D21. Validación reproducible

El notebook integrado fue ejecutado mediante nbconvert,
obteniendo 18 celdas, 7 celdas de código y cero errores.

### D22. Consolidación bibliográfica

Se unifican las referencias aportadas por los integrantes,
distinguiendo material docente, documentación técnica,
fuentes académicas y fuente del conjunto de datos.

Se excluyen temporalmente referencias cuya edición
o procedencia no ha sido confirmada.
