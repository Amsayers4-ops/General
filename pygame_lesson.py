import pgzrun

WIDTH = 800
HEIGHT = 600
TITLE = "My first game"

def draw():
    screen.clear()
    screen.fill("red")

    screen.draw.filled_rect(
        Rect((300,0),(200,100)),
        "Blue"
    )

    screen.draw.rect(
            Rect((300,150),(200,100)),
            "Green"
        )

pgzrun.go()