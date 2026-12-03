import requests
from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.core.window import Window

KV = """
BoxLayout:
    orientation: "vertical"
    padding: "12dp"
    spacing: "10dp"

    Label:
        text: "Traducteur (Kivy)"
        font_size: "22sp"
        size_hint_y: None
        height: "40dp"

    SpinnerRow:
        id: src_lang
        text_hint: "Langue source"
        default: "auto"

    SpinnerRow:
        id: dst_lang
        text_hint: "Langue cible"
        default: "fr"

    TextInput:
        id: txt_in
        hint_text: "Saisissez votre texte..."
        multiline: True
        font_size: "18sp"
        size_hint_y: 0.45

    Button:
        text: "Traduire"
        size_hint_y: None
        height: "48dp"
        font_size: "18sp"
        on_release: app.do_translate()

    ScrollView:
        do_scroll_x: False
        GridLayout:
            cols: 1
            size_hint_y: None
            height: self.minimum_height

            Label:
                id: status
                text: root.status_text
                size_hint_y: None
                height: self.texture_size[1] + 10
                text_size: self.width, None
                valign: "top"
                halign: "left"
                padding: [0,0,0,0]
                markup: True

            Label:
                id: result
                text: root.result_text
                font_size: "18sp"
                size_hint_y: None
                height: self.texture_size[1] + 10
                text_size: self.width, None
                valign: "top"
                halign: "left"
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.spinner import Spinner
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout

class SpinnerRow(BoxLayout):
    text_hint = StringProperty("Langue")
    default = StringProperty("fr")

    def __init__(self, **kwargs):
        super().__init__(orientation="horizontal", spacing=10, **kwargs)
        self.add_widget(Label(text=self.text_hint, size_hint_x=0.45, halign="left", valign="middle"))
        self.spinner = Spinner(
            text=self.default,
            values=[
                "auto", "en", "fr", "es", "de", "it", "pt",
                "nl", "sv", "no", "fi", "pl", "tr", "ru", "uk",
                "ar", "zh", "ja", "ko", "hi"
            ],
            size_hint_x=0.55
        )
        self.add_widget(self.spinner)

    @property
    def selected(self):
        return self.spinner.text

class TraducteurApp(App):
    result_text = StringProperty("")

    def build(self):
        self.root = Builder.load_string(KV)
        # Patch pour récupérer les labels depuis root
        self.root.status_text = "Prêt. Entrez du texte et appuyez sur **Traduire**."
        self.root.result_text = ""
        return self.root

    def get_spinners(self):
        # On récupère les deux SpinnerRow via leurs ids
        src_widget = self.root.ids.src_lang
        dst_widget = self.root.ids.dst_lang
        return src_widget.selected, dst_widget.selected

    def do_translate(self):
        src_lang, dst_lang = self.get_spinners()
        txt_in = self.root.ids.txt_in.text.strip()

        if not txt_in:
            self.root.status_text = "[color=ff3333]Veuillez saisir du texte.[/color]"
            self.root.result_text = ""
            return

        self.root.status_text = "Traduction en cours..."
        self.root.result_text = ""

        # LibreTranslate (vous pouvez changer l'URL si nécessaire)
        url = "https://libretranslate.de/translate"
        payload = {
            "q": txt_in,
            "source": src_lang,
            "target": dst_lang,
            "format": "text"
        }

        try:
            r = requests.post(url, data=payload, timeout=20)
            r.raise_for_status()
            data = r.json()
            translated = data.get("translatedText", "")

            if translated:
                self.root.result_text = translated
                self.root.status_text = "[color=33cc66]OK[/color]"
            else:
                self.root.status_text = "[color=ff3333]Réponse vide (API).[/color]"
        except Exception as e:
            self.root.status_text = f"[color=ff3333]Erreur réseau/API : {e}[/color]"

if __name__ == "__main__":
    # Optionnel (utile sur certains devices)
    Window.minimum_width = 300
    Window.minimum_height = 500
    TraducteurApp().run()

