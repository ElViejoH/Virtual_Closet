from kivy.uix.screenmanager import Screen

class HomeMenuScreen(Screen):
    """
    Pantalla principal de la aplicación.
    Aquí se visualiza el closet virtual y se maneja la navegación principal.
    """
    def navigate_to_screen(self, screen_name):
        """
        Función genérica para cambiar a cualquier otra pantalla principal.
        """
        print(f"Navegando a la pantalla: {screen_name}")
        self.manager.current = screen_name

    # Funciones específicas para la barra de navegación (bottom navigation)
    def go_to_collection(self):
        self.navigate_to_screen("collection_screen")

    def go_to_camera(self):
        self.navigate_to_screen("camera_screen")

    def go_to_account(self):
        self.navigate_to_screen("account_screen")

    def go_to_home(self):
        pass