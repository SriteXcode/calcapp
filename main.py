import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle


def random_hex_color():
    """Generate a random HEX color string."""
    return "#{:06x}".format(random.randint(0, 0xFFFFFF))


def hex_to_rgb(hex_color):
    """Convert HEX color to RGB tuple in 0-1 range for Kivy."""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) / 255.0 for i in (0, 2, 4))


class ColorBlock(BoxLayout):
    def __init__(self, hex_color, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
        self.hex_color = hex_color

        # Display area for color
        self.color_display = Widget(size_hint_y=0.8)
        with self.color_display.canvas:
            self.color_instruction = Color(*hex_to_rgb(hex_color))
            self.rect = Rectangle(size=self.color_display.size, pos=self.color_display.pos)
        self.color_display.bind(size=self._update_rect, pos=self._update_rect)

        # Label for HEX code
        self.label = Label(text=hex_color, size_hint_y=0.2)

        self.add_widget(self.color_display)
        self.add_widget(self.label)

    def _update_rect(self, instance, value):
        self.rect.size = instance.size
        self.rect.pos = instance.pos

    def set_color(self, hex_color):
        self.hex_color = hex_color
        self.color_instruction.rgb = hex_to_rgb(hex_color)
        self.label.text = hex_color

    def on_touch_down(self, touch):
        # If the touch is inside this block's color display, change color
        if self.color_display.collide_point(*touch.pos):
            new_color = random_hex_color()
            self.set_color(new_color)
            return True
        return super().on_touch_down(touch)


class PaletteApp(App):
    def build(self):
        layout = BoxLayout(orientation='horizontal')
        for _ in range(5):
            layout.add_widget(ColorBlock(random_hex_color()))
        return layout


if __name__ == '__main__':
    PaletteApp().run()
