from kivy.uix.screenmanager import Screen
from kivy.app import App
from kivy.properties import ObjectProperty

class LoginFormScreen(Screen):
    """
    Pantalla con los inputs de Usuario y Contraseña.
    """
    
    def on_enter(self):
        # ESTO ES UN DIAGNÓSTICO
        # Cuando entres a esta pantalla, imprimirá qué IDs encontró.
        print("--- DIAGNÓSTICO DE IDs ---")
        print(f"IDs encontrados: {self.ids.keys()}")
        print("--------------------------")

    def login_user(self):
        print("Intento de Login iniciado...")
        
        # 1. Intentamos acceder a los inputs
        try:
            username_text = self.ids.user_input.text.strip()
            password_text = self.ids.pass_input.text.strip()
        except AttributeError as e:
            # Si entramos aquí, es que self.ids.user_input NO existe
            print(f"ERROR CRÍTICO: No encuentro los inputs. Detalles: {e}")
            print(f"IDs disponibles: {self.ids.keys()}")
            return

        # 2. Validar vacíos
        if not username_text or not password_text:
            print("Error: Campos vacíos")
            return

        # 3. Verificar en BD
        app = App.get_running_app()
        user_id = app.db.verificar_login(username_text, password_text)

        if user_id:
            print(f"¡ÉXITO! Login correcto. ID: {user_id}")
            app.current_user_id = user_id
            
            # Limpiar y entrar
            self.ids.user_input.text = ""
            self.ids.pass_input.text = ""
            self.manager.current = 'home'
        else:
            print("FALLO: Usuario o contraseña incorrectos en la Base de Datos.")

    def go_back(self):
        self.manager.current = 'login'