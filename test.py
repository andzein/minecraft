from direct.showbase.ShowBase import ShowBase
class Game(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)
        self.model = loader.loadModel('block.egg')
        self.model.setTexture(loader.loadTexture('block.png'))
        self.model.reparentTo(render)
        self.model.setScale(1)
        self.model.setPos(-2,25,-3)
        base.camLens.setFov(90)

game = Game()
game.run()