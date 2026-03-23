# напиши свой код здесь

key_switch_camera = 'c' # камера привязана к герою или нет
key_switch_mode = 'z' # можно проходить сквозь препятствия или нет

key_forward = 'w'   # шаг вперёд (куда смотрит камера)
key_back = 's'      # шаг назад
key_left = 'a'      # шаг влево (вбок от камеры)
key_right = 'd'     # шаг вправо
key_up = 'e'      # шаг вверх
key_down = 'q'     # шаг вниз

key_turn_left = 'n'     # поворот камеры направо (а мира - налево)
key_turn_right = 'm'    # поворот камеры налево (а мира - направо) 

class Hero():
    def __init__(self, pos, land):
        self.land = land
        self.mode = True # режим прохождения сквозь всё
        self.hero = loader.loadModel('smiley')
        self.hero.setColor(1, 0.5, 0)
        self.hero.setScale(0.3) 
        self.hero.setPos(pos)
        self.hero.reparentTo(render)
        self.cameraBind()
        self.accept_events()
        self.mode = True

    def cameraBind(self):
        base.disableMouse()
        base.camera.setH(180)
        base.camera.reparentTo(self.hero)
        base.camera.setPos(0, 0, 1.5)
        self.cameraOn = True

    def cameraUp(self):
        pos = self.hero.getPos()
        base.mouseInterfaceNode.setPos(-pos[0], -pos[1], -pos[2]-3)
        base.camera.reparentTo(render)
        base.enableMouse()
        self.cameraOn = False


    def changeView(self):
        if self.cameraOn:
            self.cameraUp()
        else:
            self.cameraBind()

    def accept_events(self):
        base.accept('m',self.turn_right)
        base.accept('m' + '-repeat',self.turn_right)
        base.accept('n',self.turn_left)
        base.accept('n' + '-repeat',self.turn_left)

        base.accept('w',self.forward)
        base.accept('w' + '-repeat',self.forward)
        base.accept('s',self.back)
        base.accept('s' + '-repeat',self.back)
        base.accept('d',self.right)
        base.accept('d' + '-repeat',self.right)
        base.accept('a',self.left)
        base.accept('a' + '-repeat',self.left)
        base.accept('q',self.up)
        base.accept('e',self.down)
        base.accept(key_switch_camera, self.changeView)
       
    def turn_left(self):
        a = self.hero.getH()
        a = a + 5
        self.hero.setH(a)

    def turn_right(self):
        a = self.hero.getH()
        a = a - 5
        self.hero.setH(a)
    
    def just_move(self,angle):
        pos = self.look_at(angle)
        self.hero.setPos(pos)
    def try_move(self,angle):
        pass
    def move_to(self,angle):
        if self.mode:
            self.just_move(angle)
        else:
            self.try_move(angle)   
    def look_at(self,angle):
        from_x = round(self.hero.getX())
        from_y = round(self.hero.getY())
        from_z = round(self.hero.getZ())
        dx, dy = self.check_dir(angle)

        return from_x + dx, from_y + dy, from_z
    def check_dir(self,angle):
        if angle >= 0 and angle <= 20:
            return 0, -1
        elif angle > 20 and angle <= 65:
            return 1, -1
        elif angle > 65 and angle <= 110:
            return 1, 0     
        elif angle > 110 and angle <= 155:
            return 1, 1     
        elif angle > 155 and angle <= 200:
            return 0, 1
        elif angle > 200 and angle <= 245:
            return -1, 1   
        elif angle > 245 and angle <= 290:
            return -1,0
        elif angle > 290 and angle <= 335:
            return -1, -1 
        elif angle > 325 and angle <= 360:
            return 0, -1        

    def back(self):
        angle =(self.hero.getH() +180) %360
        self.move_to(angle)
    def forward(self):
        angle =(self.hero.getH() +0) %360
        self.move_to(angle)
    def right(self):
        angle =(self.hero.getH() +270) %360
        self.move_to(angle)
    def left(self):
        angle =(self.hero.getH() +90) %360
        self.move_to(angle)

    def up(self):
        a = self.hero.getZ()
        a += 1
        self.hero.setZ(a)
    def down(self):
        a = self.hero.getZ()
        a -= 1
        self.hero.setZ(a)