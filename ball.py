from pico2d import *
import math
import game_world
import game_framework

pixel_per_meter = (10.0 / 0.3)        # 10 pixel 30 cm
gravity = 9.8

class Ball:
    image = None

    def __init__(self, x = 400, y = 300, throwing_speed = 15, throwing_angle = 45):
        if Ball.image == None:
            Ball.image = load_image('ball21x21.png')
        self.x, self.y = x, y
        self.xv = throwing_speed * math.cos(math.radians(throwing_angle))
        self.yv = abs(throwing_speed * math.sin(math.radians(throwing_angle)))

    def draw(self):
        self.image.draw(self.x, self.y)

    def update(self):
        self.yv -= gravity * game_framework.frame_time

        self.x += self.xv * game_framework.frame_time * pixel_per_meter
        self.y += self.yv * game_framework.frame_time * pixel_per_meter

        if self.y < 60:
            game_world.remove_object(self)

        if self.x < 25 or self.x > 1600 - 25:
            game_world.remove_object(self)

