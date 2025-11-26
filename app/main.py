from kivy.config import Config
Config.set('graphics', 'width', '580')
Config.set('graphics', 'height', '1257')
from database import DatabaseManager # Importa tu nueva clase

    

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager
from kivy.lang import Builder

from screens.welcome_screen import WelcomeScreen
from screens.login_screen import LoginScreen
from screens.signup_screen import SignUpScreen
from screens.login_form_screen import LoginFormScreen
from screens.home_menu_screen import HomeMenuScreen 
from screens.camera_screen import CameraScreen
from screens.collection_screen import CollectionScreen
from screens.account_screen import AccountScreen
from screens.tagging_screen import TaggingScreen


class VirtualClosetApp(App):
    db = DatabaseManager()
    # Variable para guardar quién inició sesión (None al principio)
    current_user_id = None 

    def build(self):
         # ... (tu código igual) ...
            pass 
    def build(self):
        sm = ScreenManager()

        Builder.load_file("screens/welcome_screen.kv")
        Builder.load_file("screens/login_screen.kv")
        Builder.load_file("screens/signup_screen.kv")
        Builder.load_file("screens/login_form_screen.kv")
        Builder.load_file("screens/home_menu_screen.kv")
        Builder.load_file("screens/camera_screen.kv")
        Builder.load_file("screens/collection_screen.kv")
        Builder.load_file("screens/account_screen.kv")
        Builder.load_file("screens/tagging_screen.kv")

        sm.add_widget(WelcomeScreen(name="welcome"))
        sm.add_widget(LoginScreen(name="login"))
        sm.add_widget(SignUpScreen(name="signup"))
        sm.add_widget(LoginFormScreen(name="login_form"))
        sm.add_widget(HomeMenuScreen(name="home"))
        sm.add_widget(CameraScreen(name="camera_screen"))
        sm.add_widget(CollectionScreen(name="collection_screen"))
        sm.add_widget(AccountScreen(name="account_screen"))         
        sm.add_widget(TaggingScreen(name="tagging_screen"))    

           
        

        return sm


if __name__ == '__main__':
    VirtualClosetApp().run()
