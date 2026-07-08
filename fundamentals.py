from py5 import *

def setup():
    background(0)

def settings():
    size(800, 800)

class Ball:

    def __init__(self):
        self.x = 400.0
        self.y = 400.0
        self.speed_y = 0.0

    
    def update_ball(self):
        if self.y - 10>= 0:
            self.speed_y -= 0.1
            self.y += self.speed_y 
        else:
            self.speed_y = -0.8*self.speed_y
            self.y += self.speed_y
        ellipse(self.x, self.y, 10, 10)

bola = Ball()
def draw():
    global bola
    background(0)
    push_matrix()
    translate(0, 800)
    scale(1,-1)
    bola.update_ball()
    pop_matrix()
    text(f"Ball pos_y: + {int(bola.y)}", 10, 10)
    
    
    
run_sketch()