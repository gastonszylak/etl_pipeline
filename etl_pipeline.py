import pandas as pd
from sqlalchemy import create_engine
import io

print("🚀 INICIANDO PIPELINE ETL...\n")

# ==========================================
csv_sucio = """id_venta,cliente,fecha,monto,estado
1,  JUAN PEREZ,2023-01-15,1500.50,COMPLETADO
2,maria gomez  ,15-01-2023,200.00,pendiente
3,Carlos Ruiz,2023/01/16,,Cancelado
4,LUIS Silva,2023-01-17,350.75,Completado
5,Ana ,,,
"""

print("📥 Cargando datos sucios desde CSV...")
df = pd.read_csv(io.StringIO(csv_sucio))
print(df)
print("-" * 50)

# 2. TRANSFORM (Transformación y Limpieza)
# Usamos Pandas para aplicar reglas de negocio y limpiar la basura.
# ==========================================

print("🧹 2. TRANSFORM: Limpiando datos...")

df = df.dropna(subset=['monto', 'fecha'])

df['cliente'] = df['cliente'].str.strip().str.title()

df['estado'] = df['estado'].str.strip().str.upper()

df['fecha'] = pd.to_datetime(df['fecha'], format='mixed')

print(df)
print("-" * 50)

# ==========================================
# 3. LOAD (Carga a Base de Datos SQL)
# Nos conectamos al motor local de MySQL y creamos/reemplazamos la tabla limpia.
# ==========================================
print("📤 3. LOAD: Conectando a MySQL...")

usuario = "root"
contrasena = "22307706GAS" 
base_datos = "ecommerce_pro"

try:
    # Creamos el "motor" de conexión (Connection String)
    conexion = f"mysql+pymysql://{usuario}:{contrasena}@localhost:3306/{base_datos}"
    engine = create_engine(conexion)
    
    df.to_sql(name='ventas_limpias', con=engine, if_exists='replace', index=False)
    
    print("✅ ¡ÉXITO! Pipeline finalizado. La tabla 'ventas_limpias' fue inyectada en MySQL.")
    
except Exception as e:
    print("❌ Error al conectar con la base de datos. Verificá que MySQL esté encendido, la contraseña sea correcta y la base de datos exista.")
    print(e)

