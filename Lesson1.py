import pgzrun

WIDTH = 500
HEIGHT = 500
TITLE = "Activity 1"

def draw():
    screen.clear()
    screen.fill("black")

    screen.draw.rect(
        Rect((300,0),(200,500)),
        "purple"
    )

pgzrun.go()