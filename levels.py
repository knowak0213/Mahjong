from layout import LAYOUT1, LAYOUT2, LAYOUT3

class Level:
    def get_layout(self):
        raise NotImplementedError("Subclass must implement get_layout()")


class Level1(Level):
    def get_layout(self):
        return LAYOUT1


class Level2(Level):
    def get_layout(self):
        return LAYOUT2


class Level3(Level):
    def get_layout(self):
        return LAYOUT3
