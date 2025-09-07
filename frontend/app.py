from kivy.app import App
from kivy.uix.screenmanager import ScreenManager

# importa telas separadas
from screens.login import LoginScreen
from screens.home import HomeScreen
from screens.request_pickup import RequestScreen
from screens.ticket import TicketScreen


class RetiradaApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(HomeScreen(name='home'))
        sm.add_widget(RequestScreen(name='request'))
        sm.add_widget(TicketScreen(name='ticket'))
        return sm


if __name__ == '__main__':
    RetiradaApp().run()
