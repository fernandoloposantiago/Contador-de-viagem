from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.graphics import Color, Rectangle
from datetime import datetime


class Tela(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='horizontal', **kwargs)

        # 📅 DATA DA VIAGEM
        self.data_viagem = datetime(2026, 6, 3, 8, 0)

        # 🖼️ IMAGEM (60%)
        self.imagem = Image(
            source="fundo.png",
            allow_stretch=True,
            keep_ratio=True,
            size_hint=(0.6, 1)
        )
        self.add_widget(self.imagem)

        # ⬛ PAINEL (40%)
        self.painel = BoxLayout(
            orientation='vertical',
            padding=40,
            spacing=20,
            size_hint=(0.4, 1)
        )

        with self.painel.canvas.before:
            Color(0, 0, 0, 0.75)
            self.rect = Rectangle(size=self.size, pos=self.pos)

        self.painel.bind(size=self._update_rect, pos=self._update_rect)

        # 🔝 ESPAÇO SUPERIOR (empurra pra baixo)
        self.painel.add_widget(Label(size_hint=(1, 0.2)))

        # 🏨 LOCAL
        self.hotel = Label(
            text="[b]🏨 Porto Seguro[/b]",
            markup=True,
            font_size='22sp',
            color=(1, 1, 1, 1),
            size_hint=(1, 0.15)
        )
        self.painel.add_widget(self.hotel)

        # ✈️ TÍTULO
        self.titulo = Label(
            text="[b]✈️ Viagem 2026[/b]",
            markup=True,
            font_size='26sp',
            color=(0.2, 0.6, 1, 1),
            size_hint=(1, 0.15)
        )
        self.painel.add_widget(self.titulo)

        # ⏳ CONTADOR
        self.contador = Label(
            text="Carregando...",
            markup=True,
            font_size='24sp',
            color=(0.2, 0.6, 1, 1),
            size_hint=(1, 0.3)
        )
        self.painel.add_widget(self.contador)

        # 🔽 ESPAÇO INFERIOR
        self.painel.add_widget(Label(size_hint=(1, 0.2)))

        self.add_widget(self.painel)

        Clock.schedule_interval(self.atualizar, 1)

    def _update_rect(self, *args):
        self.rect.pos = self.painel.pos
        self.rect.size = self.painel.size

    def atualizar(self, dt):
        agora = datetime.now()

        if agora >= self.data_viagem:
            self.contador.text = "[b]🚀 Boa viagem![/b]"
            return

        diff = self.data_viagem - agora

        dias_total = diff.days
        segundos = diff.seconds

        horas = segundos // 3600
        minutos = (segundos % 3600) // 60
        segundos = segundos % 60

        meses = dias_total // 30
        dias = dias_total % 30

        self.contador.text = (
            f"[size=32][b]{meses}[/b][/size] meses\n\n"
            f"[size=32][b]{dias}[/b][/size] dias\n\n"
            f"[size=26][b]{horas}[/b][/size]h "
            f"[size=26][b]{minutos}[/b][/size]m "
            f"[size=26][b]{segundos}[/b][/size]s"
        )


class MeuApp(App):
    def build(self):
        return Tela()


if __name__ == "__main__":
    MeuApp().run()