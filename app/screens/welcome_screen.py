from kivy.uix.screenmanager import Screen
from kivy.core.window import Window

class WelcomeScreen(Screen):
    def on_touch_down(self, touch):
        # When the user taps anywhere → go to login screen
        self.manager.current = "login"
        return True
