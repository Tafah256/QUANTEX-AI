
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.spinner import Spinner
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
from kivy.utils import get_color_from_hex

Window.clearcolor = get_color_from_hex("#080D16")


class QuantexScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(
            orientation="vertical",
            padding=18,
            spacing=14,
            **kwargs
        )

        self.add_widget(Label(
            text="[b]QUANTEX AI[/b]",
            markup=True,
            font_size="30sp",
            color=get_color_from_hex("#35D7FF"),
            size_hint_y=None,
            height=58
        ))

        self.add_widget(Label(
            text="INTELLIGENCE MEETS TRADING.",
            font_size="12sp",
            color=get_color_from_hex("#9BEA55"),
            size_hint_y=None,
            height=28
        ))

        self.add_widget(Label(
            text="Choose a currency pair",
            size_hint_y=None,
            height=34
        ))

        self.pair = Spinner(
            text="EURUSD",
            values=("EURUSD", "GBPUSD", "USDJPY", "AUDUSD"),
            size_hint_y=None,
            height=52
        )
        self.add_widget(self.pair)

        analyze = Button(
            text="ANALYZE DEMO",
            size_hint_y=None,
            height=54,
            background_normal="",
            background_color=get_color_from_hex("#087FA5")
        )
        analyze.bind(on_press=self.analyze_market)
        self.add_widget(analyze)

        scroll = ScrollView()

        self.result = Label(
            text="Welcome to QUANTEX AI.\n\nChoose a pair and tap ANALYZE DEMO.",
            font_size="16sp",
            halign="left",
            valign="top",
            size_hint_y=None
        )

        self.result.bind(
            width=lambda obj, value: setattr(
                obj, "text_size", (value - 20, None)
            ),
            texture_size=lambda obj, value: setattr(
                obj, "height", value[1] + 24
            )
        )

        scroll.add_widget(self.result)
        self.add_widget(scroll)

        self.add_widget(Label(
            text="EDUCATIONAL SIMULATOR • NO LIVE TRADING",
            size_hint_y=None,
            height=28
        ))

    def analyze_market(self, instance):
        pair = self.pair.text

        examples = {
            "EURUSD": ("1.0800", "1.0820", "Bullish example"),
            "GBPUSD": ("1.2700", "1.2685", "Bearish example"),
            "USDJPY": ("150.20", "150.45", "Bullish example"),
            "AUDUSD": ("0.6500", "0.6510", "Bullish example")
        }

        first, latest, trend = examples[pair]

        self.result.text = (
            "QUANTEX AI - DEMO REPORT\n\n"
            f"PAIR: {pair}\n"
            f"Example starting value: {first}\n"
            f"Example latest value: {latest}\n"
            f"Illustrative trend: {trend}\n\n"
            "LEARNING NOTE\n"
            "These are fixed sample values, not live prices "
            "or predictions.\n\n"
            "DEMO MODE ONLY\n"
            "No broker connection. No real orders. "
            "No real-money trading."
        )


class QuantexAIApp(App):
    title = "QUANTEX AI"

    def build(self):
        return QuantexScreen()


if __name__ == "__main__":
    QuantexAIApp().run()
