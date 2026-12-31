from pyray import * 

class Ball:
    def __init__(self, pos: tuple, radius: float, speed: int):
        self.x = pos[0]
        self.y = pos[1]
        self.speed = speed
        self.radius = radius
        self.velocity = [1, 1]

    def update(self):
        # Verify if collide (boooommm)
        if self.x+self.radius > get_screen_width() or self.x-self.radius < 0:
            self.velocity[0] = -self.velocity[0]
        if self.y+self.radius > get_screen_height() or self.y-self.radius < 0:
            self.velocity[1] = -self.velocity[1]
        # Update positions
        self.x += int(self.velocity[0] * self.speed * get_frame_time())
        self.y += int(self.velocity[1] * self.speed * get_frame_time())

    def draw(self):
        draw_circle(int(self.x), int(self.y), self.radius, (255, 0, 0))

def main():
    height = 600
    width = 800
    init_window(width, height, "Pong")
    ball = Ball((width/2, height/2), 20, 200)

    set_target_fps(60)
    score_a = 0
    score_b = 0
    while not window_should_close():
        ball.update()

        begin_drawing()
        clear_background(BLACK)

        ball.draw()

        end_drawing()

    close_window()

if __name__ == '__main__':
    main()
