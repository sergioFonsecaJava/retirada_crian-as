from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from services.api import api


class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        box = BoxLayout(orientation='vertical', padding=20, spacing=10)
        self.phone = TextInput(hint_text="Telefone (+55...)", multiline=False)
        btn = Button(text="Entrar"); btn.bind(on_release=self.do_login)
        self.msg = Label(text="")
        box.add_widget(self.phone); box.add_widget(btn); box.add_widget(self.msg)
        self.add_widget(box)

    def do_login(self, *_):
        try:
            api.login(self.phone.text.strip())
            self.manager.current = 'home'
        except Exception as e:
            self.msg.text = f"Erro: {e}"
