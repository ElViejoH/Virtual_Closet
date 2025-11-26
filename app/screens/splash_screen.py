from kivy.uix.screenmanager import Screen
from kivy.clock import Clock


class SplashScreen(Screen):
    def on_enter(self):
        # automatically go to login after 2 seconds
        Clock.schedule_once(self.go_to_login, 2)

    def go_to_login(self, *args):
        self.manager.current = 'login'