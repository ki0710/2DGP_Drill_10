from pico2d import *

BIRD_FRAME_DATA = [
    [0, 390, 150, 180],
    [160, 390, 150, 180],
    [315, 390, 160, 150],
    [480, 390, 180, 120],
    [670, 390, 180, 120],

    [0, 195, 180, 140],
    [185, 195, 160, 140],
    [350, 195, 140, 140],
    [495, 195, 140, 140],
    [640, 195, 140, 140],

    [0, 0, 150, 140],
    [155, 0, 150, 140],
    [310, 0, 180, 140],
    [495, 0, 180, 180],
    [690, 0, 140, 180],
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
        self.frame = (self.frame + 1) % self.max_frame
        if self.x < 0:
            self.dir = 1
        elif self.x > 1600:
            self.dir = -1
        self.x += self.dir * 10
        pass

    def draw(self):
        frame_data = BIRD_FRAME_DATA[self.frame]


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