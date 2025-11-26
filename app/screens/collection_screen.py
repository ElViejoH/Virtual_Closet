import os
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty
from kivy.app import App

# Widget individual (La tarjeta que representa cada prenda)
class ClosetItem(BoxLayout):
    image_source = StringProperty('') # Ruta de la foto
    text_tipo = StringProperty('')    # Título (Ej: Camiseta)
    text_info = StringProperty('')    # Subtítulo (Ej: Rojo - Algodón)

class CollectionScreen(Screen):
    def on_enter(self):
        """
        Se ejecuta AUTOMÁTICAMENTE cada vez que entras a esta pantalla.
        """
        self.load_clothes()

    def load_clothes(self):
        app = App.get_running_app()
        current_user = app.current_user_id
        
        # Lista vacía por defecto
        data_list = []

        if current_user:
            try:
                # 1. Pedir prendas a la Base de Datos
                # Retorna una lista de diccionarios: [{'image_path': '...', 'tipo': '...'}, ...]
                data = app.db.obtener_prendas_de_usuario(current_user)
                
                print(f"Prendas encontradas: {len(data)}") # Debug para ver en consola

                # 2. Formatear para la Interfaz (RecycleView)
                for item in data:
                    # Verificamos si la imagen existe para evitar errores visuales
                    ruta_img = item['image_path']
                    if not os.path.exists(ruta_img):
                        print(f"Advertencia: Imagen no encontrada en {ruta_img}")
                        # Podrías poner una imagen por defecto aquí si quieres
                        # ruta_img = "assets/ui_icons/default_clothing.png"

                    # Agregamos a la lista visual
                    data_list.append({
                        'image_source': ruta_img,
                        'text_tipo': item['tipo'],
                        'text_info': f"{item['color']} - {item['material']}"
                    })
            except Exception as e:
                print(f"Error cargando ropa: {e}")
        
        # 3. Inyectar datos en la vista (RV)
        if 'rv' in self.ids:
            self.ids.rv.data = data_list
            self.ids.rv.refresh_from_data() # Forzar actualización visual

    # --- NAVEGACIÓN ---
    def go_to_home(self):
        self.manager.current = 'home'

    def go_to_collection(self):
        pass # Ya estamos aquí

    def go_to_camera(self):
        self.manager.current = 'camera_screen'

    def go_to_account(self):
        self.manager.current = 'account_screen'