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
                text: app.status_text
                size_hint_y: None
                height: self.texture_size[1] + 10
                text_size: self.width, None
                valign: "top"
                halign: "left"
                markup: True

            Label:
                id: result
                text: app.result_text
                font_size: "18sp"
                size_hint_y: None
                height: self.texture_size[1] + 10
                text_size: self.width, None
                valign: "top"
                halign: "left"
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.spinner import Spinner

class SpinnerRow(BoxLayout):
    text_hint = StringProperty("Langue")
    default = StringProperty("fr")

    def __init__(self, **kwargs):
        super().__init__(orientation="horizontal", spacing=10, **kwargs)
        self.add_widget(Label(text=self.text_hint, size_hint_x=0.45))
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
    status_text = StringProperty("Prêt. Entrez du texte et appuyez sur **Traduire**.")
    result_text = StringProperty("")

    def build(self):
        self.root = Builder.load_string(KV)
        return self.root

    def get_spinners(self):
        return self.root.ids.src_lang.selected, self.root.ids.dst_lang.selected

    def _detect_lang(self, text):
        """Détection très basique pour remplacer 'auto' (MyMemory ne le gère pas bien)."""
        if any('\u0600' <= c <= '\u06FF' for c in text):
            return "ar"
        if any('\u4e00' <= c <= '\u9fff' for c in text):
            return "zh"
        if any('\u3040' <= c <= '\u30ff' for c in text):
            return "ja"
        if any('\uac00' <= c <= '\ud7af' for c in text):
            return "ko"
        if any('\u0400' <= c <= '\u04FF' for c in text):
            return "ru"
        return "en"  # fallback

    def do_translate(self):
        src, dst = self.get_spinners()
        txt = self.root.ids.txt_in.text.strip()

        if not txt:
            self.status_text = "[color=ff3333]Veuillez saisir du texte.[/color]"
            self.result_text = ""
            return

        if src == "auto":
            src = self._detect_lang(txt)

        self.status_text = "Traduction en cours..."
        self.result_text = ""

        # MyMemory : gratuit, sans clé API
        url = "https://api.mymemory.translated.net/get"
        params = {"q": txt, "langpair": f"{src}|{dst}"}

        try:
            r = requests.get(url, params=params, timeout=20)
            r.raise_for_status()
            data = r.json()
            translated = data.get("responseData", {}).get("translatedText", "")

            if translated:
                self.result_text = translated
                self.status_text = "[color=33cc66]OK[/color]"
            else:
                self.status_text = "[color=ff3333]Réponse vide (API).[/color]"
        except Exception as e:
            self.status_text = f"[color=ff3333]Erreur réseau/API : {e}[/color]"

if __name__ == "__main__":
    Window.minimum_width = 300
    Window.minimum_height = 500
    TraducteurApp().run()
