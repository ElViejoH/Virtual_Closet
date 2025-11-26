from kivy.uix.screenmanager import Screen
from kivy.app import App

class SignUpScreen(Screen):
    """
    Pantalla para registrar nuevos usuarios.
    """
    
    def sign_up(self):
        # 1. Obtener datos de los inputs (Usamos .strip() para limpiar espacios)
        # Nota: Usamos try/except por si acaso los IDs no coinciden en el KV
        try:
            username = self.ids.user_input.text.strip()
            email = self.ids.email_input.text.strip()
            password = self.ids.pass_input.text.strip()
        except AttributeError:
            print("Error: Revisa los IDs en el archivo .kv")
            return

        # 2. Validaciones básicas
        if not username or not email or not password:
            print("Error: Todos los campos son obligatorios")
            return

        if "@" not in email:
            print("Error: El correo no parece válido")
            return

        # 3. Llamar a la Base de Datos
        app = App.get_running_app()
        
        # Intentamos registrar
        if app.db.registrar_usuario(username, email, password):
            print(f"¡Éxito! Usuario '{username}' creado.")
            
            # 4. Limpiar campos
            self.ids.user_input.text = ""
            self.ids.email_input.text = ""
            self.ids.pass_input.text = ""
            
            # 5. Redirigir al Login para que el usuario inicie sesión
            self.manager.current = 'login'
            
            # Opcional: Si prefieres que entre directo sin loguearse de nuevo:
            # user_id = app.db.verificar_login(username, password)
            # app.current_user_id = user_id
            # self.manager.current = 'home'
            
        else:
            print("Error: El usuario ya existe o hubo un fallo en la base de datos.")

    def go_back(self):
        """Volver a la pantalla de login (landing)"""
        self.manager.current = "login"