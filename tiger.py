import pgzrun
import random
WIDTH = 400
HEIGHT = 400
t = Actor("tiger")
t.x = 100
t.y = 150
a = Actor("human")
b= Actor("deer") 
c= Actor("buffalo") 
d= Actor("boar")  
Actors = [a, b, c, d]
current_actor = 0
Actors[current_actor].x = random.randint(0,350)
Actors[current_actor].y = random.randint(0,350)
message = "TigerClicked"
color = "lightgreen"
score = 0
Game_over = False
def draw():
    screen.blit("background",(0,0))
    t.draw()
    Actors[current_actor].draw()
    screen.draw.text(("Score: " + str(score)),(100, 350), color = "red", fontsize = 50)
    screen.draw.text(message,(50, 20),color="red",fontsize=40 )
    if Game_over ==True:
        screen.fill("red")
        screen.draw.text(("Game Over: " + str(score)),(100, 100), color = "red", fontsize = 50)

def update():
    global score, current_actor, message
    if keyboard.left:
        t.x -= 2
    if keyboard.right:
        t.x += 2
    if keyboard.up:
        t.y -= 2
    if keyboard.down:
        t.y += 2
    if t.colliderect(Actors[current_actor]):
        current_actor = (current_actor + 1) % len(Actors)
        x  = random.randint(0,330)
        y = random.randint(0,330)
        Actors[current_actor].x = x
        Actors[current_actor].y = y
        score += 1
def timer():
    global Game_over
    Game_over = True
clock.schedule(timer, 60.0)
pgzrun.go()