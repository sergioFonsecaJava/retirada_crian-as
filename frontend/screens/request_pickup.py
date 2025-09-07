from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from services.api import api

class RequestScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.student_id = None
        box = BoxLayout(orientation='vertical', padding=20, spacing=10)
        self.eta = TextInput(hint_text="Chego em (minutos)", multiline=False)
        self.note = TextInput(hint_text="Observação (opcional)")
        btn = Button(text="Solicitar retirada"); btn.bind(on_release=self.create)
        self.msg = Label(text="")
        for w in (self.eta, self.note, btn, self.msg): box.add_widget(w)
        self.add_widget(box)

    def create(self, *_):
        try:
            eta = int(self.eta.text)
            data = api.create_pickup(self.student_id, eta, self.note.text)
            ticket = self.manager.get_screen('ticket')
            ticket.request_id = data['id']
            ticket.pin = data['pin_code']
            ticket.qr = data['qr_token']
            self.manager.current = 'ticket'
        except Exception as e:
            self.msg.text = f"Erro: {e}"
