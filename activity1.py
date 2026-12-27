import pgzrun

WIDTH = 800
HEIGHT = 800
TITLE = "Activity 1"

def draw():
    screen.clear()
    screen.fill("black")

    screen.draw.rect(
        Rect((160,150),(400,340)),
        "purple"
    )

    screen.draw.rect(
        Rect((150,160),(420,320)),
        "purple"
    )
    screen.draw.rect(
        Rect((140,170),(440,300)),
        "purple"
    )

    screen.draw.rect(
        Rect((130,180),(460,280)),
        "purple"
    )

    screen.draw.rect(
        Rect((120,190),(480,260)),
        "purple"
    )

    screen.draw.rect(
        Rect((110,200),(500,240)),
        "purple"
    )
    screen.draw.rect(
        Rect((100,210),(520,220)),
        "purple"
    )

    screen.draw.rect(
        Rect((90,220),(540,200)),
        "purple"
    )

    screen.draw.rect(
        Rect((80,230),(560,180)),
        "purple"
    )

    screen.draw.rect(
        Rect((70,240),(580,160)),
        "purple"
    )

    screen.draw.rect(
        Rect((60,200),(600,140)),
        "purple"
    )
    screen.draw.rect(
        Rect((50,210),(620,120)),
        "purple"
    )

    screen.draw.rect(
        Rect((40,220),(640,100)),
        "purple"
    )

    screen.draw.rect(
        Rect((30,230),(660,80)),
        "purple"
    )

pgzrun.go()