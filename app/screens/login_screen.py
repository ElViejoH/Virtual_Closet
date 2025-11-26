from kivy.uix.screenmanager import Screen

class LoginScreen(Screen):
    """
    Pantalla de inicio de sesión.
    Contiene la lógica para los botones de Login, Sign Up y redes sociales.
    """
    def go_to_login_form(self):
        """Maneja el evento del botón LOG IN (continuar al formulario de login)."""
        # Por ahora, solo imprime un mensaje. La navegación se agregará más tarde.
        # Ejemplo de navegación (descomentar cuando la pantalla 'login_form' exista):
        self.manager.current = "login_form"
        pass

    def go_to_signup_form(self):
        """Maneja el evento del botón SIGN UP (ir a la pantalla de registro)."""
        # --- CAMBIO AQUÍ ---
        # Navegación actualizada para ir a la pantalla de registro
        print("Botón SIGN UP presionado. Navegando a la pantalla de registro.")
        self.manager.current = "signup" 
        pass

    def social_login(self, provider):
        """Maneja el inicio de sesión con redes sociales."""
        print(f"Iniciando sesión con: {provider}")
        # La lógica de autenticación real se implementará más tarde.
        pass

