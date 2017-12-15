from flexx import ui


class ValueWidget:

    def __init__(self, name='', unit='', value='', disabled=False):

        with ui.VBox():
            with ui.HBox():
                self._name = ui.Label(text=name, flex=0)
                self._unit = ui.Label(text=unit, flex=1)
            self._value = ui.LineEdit(text=value, disabled=disabled)
        self.zones = None

    @property
    def value(self):
        return self._value.text

    @value.setter
    def value(self, text):
        self._value.text = text
        if self.zones is not None:
            for predicate, color in self.zones:
                if predicate(text):
                    self._value.style = 'background: %s' % color
                    break

    @property
    def name(self):
        return self._name.text

    @name.setter
    def name(self, text):
        self._name.text = text

    @property
    def unit(self):
        return self._unit.text

    @unit.setter
    def unit(self, text):
        self._unit.text = text
