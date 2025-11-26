from kivy.uix.screenmanager import Screen
from kivy.properties import ObjectProperty
from kivy.clock import Clock
from datetime import datetime
import os

class CameraScreen(Screen):
    save_dir = "assets/data/clothes"

    def on_enter(self):
        if self.ids.kivy_camera.play is False:
            self.ids.kivy_camera.play = True

    def on_leave(self):
        self.ids.kivy_camera.play = False

    def capture(self):
        camera = self.ids.kivy_camera
        if not os.path.exists(self.save_dir):
            os.makedirs(self.save_dir)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = os.path.join(self.save_dir, f"item_{timestamp}.png")

        try:
            camera.export_to_png(filename)
            Clock.schedule_once(lambda dt: self.procesar_imagen(filename), 0.2)
        except Exception as e:
            print(f"Error cámara: {e}")

    def procesar_imagen(self, filepath):
        print(f"Analizando: {filepath}")
        
        datos_detectados = {
            "tipo": "Camiseta",     
            "material": "Algodón",  
            "color": "Negro"        
        }

        # Pasamos los datos a la pantalla de Tagging
        try:
            tag_screen = self.manager.get_screen('tagging_screen')
            tag_screen.image_path = filepath
            tag_screen.detected_data = datos_detectados
            
            self.manager.current = 'tagging_screen'
        except Exception as e:
            print(f"Error navegando a tagging: {e}")



    def go_to_home(self):
        self.manager.current = "home"

    def go_to_collection(self):
        self.manager.current = "collection_screen"

    def go_to_account(self):
        self.manager.current = "account_screen"

    def go_to_camera(self):
 
        pass