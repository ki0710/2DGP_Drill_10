from pico2d import *

import game_framework

pixel_per_meter = 10.0 / 0.3
fly_speed_kmph = 50.0
fly_speed_mph = fly_speed_kmph * 1000.0 / 60.0
fly_speed_mps = fly_speed_mph / 60.0
fly_speed_pps = fly_speed_mps * pixel_per_meter

time_per_action = 0.2
action_per_time = 1.0 / time_per_action
frames_per_action = 14

BIRD_FRAME_DATA = [
    # [ X_시작, Y_시작, 너비(W), 높이(H) ]
    [   0,  337, 178, 167 ],  # Frame 0 (1행 1열)
    [ 184,  337, 178, 167 ],  # Frame 1 (1행 2열)
    [ 368,  337, 178, 167 ],  # Frame 2 (1행 3열)
    [ 552,  337, 178, 167 ],  # Frame 3 (1행 4열)
    [ 736,  337, 178, 167 ],  # Frame 4 (1행 5열)

    [   0, 168, 178, 167 ],  # Frame 5 (2행 1열)
    [ 184, 168, 178, 167 ],  # Frame 6 (2행 2열)
    [ 368, 168, 178, 167 ],  # Frame 7 (2행 3열)
    [ 552, 168, 178, 167 ],  # Frame 8 (2행 4열)
    [ 736, 168, 178, 167 ],  # Frame 9 (2행 5열)

    [   0, 0, 178, 167 ],  # Frame 10 (3행 1열)
    [ 184, 0, 178, 167 ],  # Frame 11 (3행 2열)
    [ 368, 0, 178, 167 ],  # Frame 12 (3행 3열)
    [ 552, 0, 178, 167 ],  # Frame 13 (3행 4열)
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
                30, 30
            )
        else:
            self.image.clip_composite_draw(
                x, y, w, h,
                0, 'h',
                self.x, self.y,
                30, 30
            )
        pass