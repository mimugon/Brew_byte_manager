import sqlite3

def crear_base_cafeteria():
    # Conexión (si no existe, se crea el archivo)
    conexion = sqlite3.connect('gestion_cafeteria.db')
    cursor = conexion.cursor()

    # 1. Tabla de INSUMOS (Granos, Leche, Jarabes, etc.)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS insumos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre_insumo TEXT NOT NULL,
            stock_actual INTEGER,
            proveedor TEXT
        )
    ''')

    # 2. Tabla de PRODUCTOS del Menú (Relacionada con Insumos)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre_plato TEXT NOT NULL,
            categoria TEXT, -- Café, Pastelería, Bebida Fría
            precio REAL,
            id_insumo_principal INTEGER,
            FOREIGN KEY (id_insumo_principal) REFERENCES insumos (id)
        )
    ''')

    # 3. Tabla de BARISTAS
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS baristas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellido TEXT NOT NULL,
            especialidad TEXT, -- Arte Latte, Filtrados, Tostado
            turno TEXT -- Mañana, Tarde, Noche
        )
    ''')

    # Datos de ejemplo iniciales
    insumos_iniciales = [
        ('Granos Arábica', 50, 'Cafetales del Sur'),
        ('Leche de Almendras', 24, 'EcoLácteo'),
        ('Chocolate Amargo', 10, 'Cacao Real')
    ]
    
    cursor.executemany('INSERT INTO insumos (nombre_insumo, stock_actual, proveedor) VALUES (?, ?, ?)', insumos_iniciales)

    # Producto de ejemplo: Capuchino vinculado al insumo Granos (id 1)
    cursor.execute('INSERT INTO productos (nombre_plato, categoria, precio, id_insumo_principal) VALUES (?, ?, ?, ?)', 
                   ('Capuchino Italiano', 'Café', 3500.0, 1))

    conexion.commit()
    conexion.close()
    print("Base de datos 'gestion_cafeteria.db' creada exitosamente.")

if __name__ == "__main__":
    crear_base_cafeteria()
