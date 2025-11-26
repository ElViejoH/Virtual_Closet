import sqlite3
import hashlib

class DatabaseManager:
    def __init__(self, db_name="closet.db"):
        self.db_name = db_name
        self.create_tables()

    def connect(self):
        return sqlite3.connect(self.db_name)

    def create_tables(self):
        """Crea las tablas si no existen."""
        conn = self.connect()
        cursor = conn.cursor()
        
        # 1. Tabla de Usuarios
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT,
            password TEXT NOT NULL
        )
        """)

        # 2. Tabla de Prendas (Con referencia al usuario)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS prendas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            image_path TEXT,
            tipo TEXT,
            material TEXT,
            color TEXT,
            fecha TEXT,
            FOREIGN KEY(user_id) REFERENCES usuarios(id)
        )
        """)
        
        conn.commit()
        conn.close()

    # --- FUNCIONES DE USUARIO ---

    def registrar_usuario(self, username, email, password):
        """Retorna True si se crea, False si ya existe."""
        conn = self.connect()
        cursor = conn.cursor()
        
        # Hasheamos la contraseña por seguridad (básico)
        pwd_hash = hashlib.sha256(password.encode()).hexdigest()
        
        try:
            cursor.execute("INSERT INTO usuarios (username, email, password) VALUES (?, ?, ?)", 
                           (username, email, pwd_hash))
            conn.commit()
            success = True
        except sqlite3.IntegrityError:
            success = False # El usuario ya existe
        finally:
            conn.close()
        return success

    def verificar_login(self, username, password):
        """Retorna el ID del usuario si es correcto, o None si falla."""
        conn = self.connect()
        cursor = conn.cursor()
        
        pwd_hash = hashlib.sha256(password.encode()).hexdigest()
        
        cursor.execute("SELECT id FROM usuarios WHERE username = ? AND password = ?", 
                       (username, pwd_hash))
        result = cursor.fetchone()
        conn.close()
        
        if result:
            return result[0] # Retorna el ID (ej: 1)
        return None
    # ... (dentro de DatabaseManager) ...

    def obtener_info_usuario(self, user_id):
        """Devuelve (username, email) dado un ID de usuario."""
        conn = self.connect()
        cursor = conn.cursor()
        
        cursor.execute("SELECT username, email FROM usuarios WHERE id = ?", (user_id,))
        result = cursor.fetchone() # Devuelve una tupla (nombre, email) o None
        
        conn.close()
        return result

    # --- FUNCIONES DE PRENDAS ---

    def guardar_prenda(self, user_id, data):
        """Guarda una prenda vinculada a un usuario."""
        conn = self.connect()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO prendas (user_id, image_path, tipo, material, color, fecha)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (user_id, data['image_path'], data['tipo'], data['material'], data['color'], data['fecha']))
        
        conn.commit()
        conn.close()
        
    def verificar_login(self, username, password):
        conn = self.connect()
        cursor = conn.cursor()
        
        # IMPORTANTE: Encriptar la contraseña introducida para compararla con la guardada
        pwd_hash = hashlib.sha256(password.encode()).hexdigest()
        
        cursor.execute("SELECT id FROM usuarios WHERE username = ? AND password = ?", 
                       (username, pwd_hash))
        result = cursor.fetchone()
        conn.close()
        
        if result:
            return result[0]
        return None

    def obtener_prendas_de_usuario(self, user_id):
        """Devuelve lista de diccionarios con las prendas de ESE usuario."""
        conn = self.connect()
        cursor = conn.cursor() # DictCursor no viene por defecto, lo hacemos manual
        
        cursor.execute("SELECT image_path, tipo, material, color FROM prendas WHERE user_id = ?", (user_id,))
        rows = cursor.fetchall()
        conn.close()
        
        prendas = []
        for row in rows:
            prendas.append({
                "image_path": row[0],
                "tipo": row[1],
                "material": row[2],
                "color": row[3]
            })
        return prendas