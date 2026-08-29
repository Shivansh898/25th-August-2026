import pgzrun
import random

WIDTH = 400
HEIGHT = 400
a = Actor("alien")
a.x = 200
a.y = 300
message = "AppleClicked"
color = "light green"
score = 0
Game_over = False
def draw():
    screen.fill(color)
    screen.draw.text(message,(100, 5), color = "blue", fontsize = 50)
    a.draw()
    if Game_over ==True:
            screen.fill("red")
            screen.draw.text(("Game Over: " + str(score)),(100, 100), color = "black", fontsize = 50)
    
def on_mouse_down(pos):  
    global message, color, score
    screen.draw.text(("Score: " + str(score)),(100, 350), color = "blue", fontsize = 50)  
    if a.collidepoint(pos):
        WIDTH_random = random.randint(50, 350)
        HEIGHT_random = random.randint(50, 350)
        a.x = WIDTH_random
        a.y = HEIGHT_random
        message = "Good shot!"
        color = "light green"
        screen.fill(color)
        score = score + 1
    else:
        message = "Try again!"
        color = "orange"
        screen.fill(color)
        score = score -1

def timer():
    global Game_over
    Game_over = True

clock.schedule(timer, 10.0)
pgzrun.go()