from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.clock import Clock
from services.api import api

class TicketScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.request_id = None; self.pin = ""; self.qr = ""
        self.box = BoxLayout(orientation='vertical', padding=20, spacing=10)
        self.lbl = Label(text=""); self.box.add_widget(self.lbl); self.add_widget(self.box)
        self._event = None

    def on_enter(self, *args):
        self.update_text()
        self._event = Clock.schedule_interval(lambda *_: self.refresh(), 5)

    def on_leave(self, *args):
        if self._event: self._event.cancel()

    def update_text(self):
        self.lbl.text = f"Pedido #{self.request_id}\nPIN: {self.pin}\nQR: {self.qr}\n(Aguarde aprovações)"

    def refresh(self):
        data = api.get_pickup(self.request_id)
        self.lbl.text = f"Pedido #{self.request_id}\nStatus: {data['status']}\nPIN: {data['pin_code']}\nQR: {data['qr_token']}"
