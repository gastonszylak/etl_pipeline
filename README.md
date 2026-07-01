# etl_pipeline
# 🚀 Automated ETL Pipeline | Data Cleaning & SQL Injection

¡Bienvenido al repositorio de mi **Pipeline ETL Automatizado**! 🗄️

Este proyecto es un script de Ingeniería de Datos diseñado para extraer información cruda, aplicar reglas exhaustivas de *Data Quality* y cargar los datos limpios en una base de datos relacional sin intervención manual.

## 🎯 El Problema de Negocio (Business Value)
En entornos corporativos, los datos suelen llegar en formatos desestructurados, con valores nulos, fechas inconsistentes y errores de tipeo. Limpiar esto manualmente en Excel no es escalable y genera cuellos de botella operativos. 
Esta solución automatiza el proceso de principio a fin (End-to-End), garantizando la **Gobernanza de Datos** y asegurando que los analistas de BI y los modelos de Machine Learning consuman información 100% confiable y normalizada.

## 🛠️ Stack Tecnológico
* **Lenguaje Core:** `Python`
* **Procesamiento y Limpieza (Transform):** `Pandas`
* **Motor de Base de Datos (Load):** `MySQL`
* **Conexión ORM:** `SQLAlchemy` & `PyMySQL`

## ⚙️ Arquitectura del Pipeline (Fases)
1. **EXTRACT (Extracción):** Ingesta de datos crudos simulando un archivo CSV/Excel corrupto proveniente de un sistema Legacy.
2. **TRANSFORM (Transformación):** * Eliminación de valores nulos críticos y datos huérfanos (`dropna`).
   * Estandarización de cadenas de texto (Strip, Title, Upper) para evitar duplicaciones categóricas en la base de datos.
   * Normalización y casteo automático de múltiples formatos de fecha a `datetime`.
3. **LOAD (Carga):** Conexión programática directa al motor relacional (MySQL) e inyección estructurada de la tabla limpia, dejándola lista para su uso en producción.

## 🚀 Cómo ejecutar el proyecto localmente

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/tu-usuario/automated-etl-pipeline.git](https://github.com/tu-usuario/automated-etl-pipeline.git)
   cd automated-etl-pipeline
