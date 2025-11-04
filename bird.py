from pico2d import *

import game_framework

pixel_per_meter = 10.0 / 0.3
fly_speed_kmph = 50.0
fly_speed_mph = fly_speed_kmph * 1000.0 / 60.0
fly_speed_mps = fly_speed_mph / 60.0
fly_speed_pps = fly_speed_mps * pixel_per_meter

time_per_action = 0.2
action_per_time = 1.0 / time_per_action
frames_per_action = 15

BIRD_FRAME_DATA = [
    [0, 390, 150, 180],  # Frame 0 (1행 1열)
    [155, 390, 150, 180],  # Frame 1
    [310, 390, 160, 150],  # Frame 2
    [475, 390, 180, 120],  # Frame 3
    [660, 390, 180, 120],  # Frame 4

    [0, 194, 180, 140],  # Frame 5 (2행 1열)
    [185, 194, 160, 140],  # Frame 6
    [350, 194, 140, 140],  # Frame 7
    [495, 194, 140, 140],  # Frame 8
    [640, 194, 140, 140],  # Frame 9

    [0, 0, 150, 140],  # Frame 10 (3행 1열)
    [155, 0, 150, 140],  # Frame 11
    [310, 0, 180, 140],  # Frame 12
    [495, 0, 180, 180],  # Frame 13
    [680, 0, 140, 180]  # Frame 14 (총 15개 프레임)
]


class Bird:
    def __init__(self):
        self.image = load_image('bird_animation.png')
        self.x = 0
        self.y = 500
        self.dir = 1
        self.frame = 0
        self.max_frame = len(BIRD_FRAME_DATA)
        pass

    def update(self):
        self.frame = (self.frame + frames_per_action * action_per_time * game_framework.frame_time) % len(BIRD_FRAME_DATA)
        if self.x < 0:
            self.dir = 1
        elif self.x > 1600:
            self.dir = -1
        self.x += self.dir * fly_speed_pps * game_framework.frame_time
        pass

    def draw(self):
        frame_int = int(self.frame)
        frame_data = BIRD_FRAME_DATA[frame_int]


        x = frame_data[0]
        y = frame_data[1]
        w = frame_data[2]
        h = frame_data[3]

        if self.dir == 1:
            self.image.clip_draw(
                x, y, w, h,
                self.x, self.y,
                w, h
            )
        else:
            self.image.clip_composite_draw(
                x, y, w, h,
                0, 'h',
                self.x, self.y,
                w, h
            )
        pass