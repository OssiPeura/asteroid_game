from circleshape import *
from constants import *
from logger import log_state,log_event
import random
class Asteroid(CircleShape):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)
    def draw(self,screen):
        pygame.draw.circle(screen,"white", self.position,self.radius,LINE_WIDTH)
    def update(self,dt):
        self.position+=self.velocity*dt
    def split(self):
        self.kill()
        if self.radius<=ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            new_radius=self.radius-ASTEROID_MIN_RADIUS
            random_num=random.uniform(20,50)
            asteroid_1=Asteroid(self.position.x,self.position.y,new_radius)
            new_vec_1=self.velocity.rotate(random_num)
            new_vec_1*=1.2
            asteroid_1.velocity=new_vec_1
            asteroid_2=Asteroid(self.position.x,self.position.y,new_radius)
            new_vec_2=self.velocity.rotate(-random_num)
            new_vec_2*=1.2
            asteroid_2.velocity=new_vec_2