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
