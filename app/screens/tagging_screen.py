import json
import os
import time
from datetime import datetime
from kivy.uix.screenmanager import Screen
from kivy.properties import StringProperty, DictProperty
from kivy.app import App



    

class TaggingScreen(Screen):
    image_path = StringProperty('')
    detected_data = DictProperty({}) 
    def save_item(self):
        app = App.get_running_app()
        current_user = app.current_user_id
        
        if current_user is None:
            print("Error: No hay usuario logueado")
            return

        final_data = {
            "image_path": self.image_path,
            "tipo": self.ids.input_tipo.text.strip(),
            "material": self.ids.input_material.text.strip(),
            "color": self.ids.input_color.text.strip(),
            "fecha": datetime.now().strftime("%Y-%m-%d")
        }
        
        # GUARDAR EN SQLITE
        app.db.guardar_prenda(current_user, final_data)
        
        self.manager.current = 'collection_screen'

    def on_pre_enter(self):
        # Rellenar los inputs con lo que "adivinó" la IA o el análisis
        self.ids.preview_image.source = self.image_path
        self.ids.input_tipo.text = self.detected_data.get('tipo', '')
        self.ids.input_material.text = self.detected_data.get('material', '')
        self.ids.input_color.text = self.detected_data.get('color', '')

    def save_item(self):
        final_data = {
            "id": f"item_{int(time.time())}",
            "image_path": self.image_path,
            "tipo": self.ids.input_tipo.text.strip(),
            "material": self.ids.input_material.text.strip(),
            "color": self.ids.input_color.text.strip(),
            "fecha": datetime.now().strftime("%Y-%m-%d")
        }
        self.guardar_en_json(final_data)
        # Ir a la colección para ver el resultado
        self.manager.current = 'collection_screen'

    def guardar_en_json(self, data):
        db_file = "assets/data/database.json"
        # Asegurar que el directorio existe
        os.makedirs(os.path.dirname(db_file), exist_ok=True)
        
        db = []
        if os.path.exists(db_file):
            try:
                with open(db_file, 'r') as f:
                    db = json.load(f)
            except:
                db = []
        
        db.append(data)
        with open(db_file, 'w') as f:
            json.dump(db, f, indent=4)

    def cancel(self):
        self.manager.current = 'camera_screen'