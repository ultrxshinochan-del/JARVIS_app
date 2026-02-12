from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
import requests

API_KEY = "sk-or-v1-f646c5519effb8f3169831ec7b216fa8dc8057b>

class JarvisUI(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', **kwargs)

        self.chat = Label(text="Jarvis Ready", size_hint_y=>
        self.add_widget(self.chat)

        self.input = TextInput(size_hint_y=0.1)
        self.add_widget(self.input)

        send = Button(text="Send", size_hint_y=0.1)
        send.bind(on_press=self.send_message)
        self.add_widget(send)

    def send_message(self, instance):
        user_text = self.input.text
        self.chat.text += f"\nYou: {user_text}"
        self.input.text = ""

        reply = "Thinking..."

^G Help     ^O Write Out^F Where Is ^K Cut      ^T Execute
^X Exit     ^R Read File^\ Re
