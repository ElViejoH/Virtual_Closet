from kivy.uix.screenmanager import Screen
from kivy.app import App
from kivy.properties import StringProperty

class AccountScreen(Screen):
    """
    Pantalla que muestra el perfil del usuario, ajustes y opción de cerrar sesión.
    """
    
    # Variables vinculables (opcional, pero útil si usas binding en KV)
    username_text = StringProperty("Cargando...")
    email_text = StringProperty("Cargando...")

    def on_pre_enter(self):
        """
        Se ejecuta justo antes de mostrar la pantalla.
        Aquí cargamos los datos reales del usuario desde la DB.
        """
        app = App.get_running_app()
        user_id = app.current_user_id

        if user_id:
            # Pedimos a la DB la info de este ID
            user_data = app.db.obtener_info_usuario(user_id)
            
            if user_data:
                # user_data es una tupla: (username, email)
                nombre, correo = user_data
                
                # Actualizamos los Labels en la interfaz (asegúrate de tener estos IDs en el KV)
                # Opción A: Modificar directamente por IDs
                if 'lbl_username' in self.ids:
                    self.ids.lbl_username.text = f"Usuario: {nombre}"
                
                if 'lbl_email' in self.ids:
                    self.ids.lbl_email.text = f"Correo: {correo}"
            else:
                print("Error: Usuario no encontrado en DB")
        else:
            print("Error: No hay sesión iniciada")
            self.manager.current = 'login'

    def logout(self):
        """Cierra sesión real."""
        print("Cerrando sesión...")
        
        app = App.get_running_app()
        
        # 1. Limpiamos la variable global de sesión
        app.current_user_id = None
        
        # 2. Navegamos al login
        self.manager.transition.direction = 'right'
        self.manager.current = "login"

    # --- Funciones de Navegación ---
    def navigate_to_screen(self, screen_name):
        self.manager.current = screen_name

    def go_to_home(self):
        self.navigate_to_screen("home")

    def go_to_collection(self):
        self.navigate_to_screen("collection_screen")

    def go_to_camera(self):
        self.navigate_to_screen("camera_screen")

    def go_to_account(self):
        pass # Ya estamos aquí

    def edit_profile(self):
        print("Función futura: Editar perfil")