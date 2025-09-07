from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from services.api import api

class HomeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.box = BoxLayout(orientation='vertical', padding=20, spacing=10)
        self.add_widget(self.box)

    def on_pre_enter(self, *args):
        self.box.clear_widgets()
        self.box.add_widget(Label(text="Selecione o aluno:"))
        students = api.list_students()
        for s in students:
            b = Button(text=s['name'])
            b.bind(on_release=lambda _, sid=s['id']: self.open_request(sid))
            self.box.add_widget(b)

    def open_request(self, student_id):
        req = self.manager.get_screen('request')
        req.student_id = student_id
        self.manager.current = 'request'
