from direct.showbase.ShowBase import ShowBase
from mapmenegare import Mapmenegare

class Game(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)
        self.lend = Mapmenegare()
        base.camLens.setFov(90)

game = Game()
game.run()