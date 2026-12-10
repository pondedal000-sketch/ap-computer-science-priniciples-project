@namespace
class SpriteKind:
    Coin = SpriteKind.create()
    Heart = SpriteKind.create()
    Goal = SpriteKind.create()
@namespace
class myTiles:
    # % blockIdentity=images._tile
    tile0 = img("""
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        """)
currentLevel = 1
levelTimes = [60, 50, 40]
enemyColumns = [3, 7, 11]
facingRight = True
walkingFrame = False
bowser: Sprite = None
enemy: Sprite = None
coin: Sprite = None
heart: Sprite = None
goal: Sprite = None
fireball: Sprite = None
standingImage = img("""
    ...5....5...
    ..555..555..
    ..77777777..
    .7755575777.
    .7515515577.
    .7555555557.
    ..55222255..
    ...555555...
    .7775555777.
    557755557755
    ..55555555..
    ..555..555..
    .ffff..ffff.
    """)
walkingImage = img("""
    ...5....5...
    ..555..555..
    ..77777777..
    .7755575777.
    .7515515577.
    .7555555557.
    ..55222255..
    ...555555...
    .7775555777.
    557755557755
    ..55555555..
    .555....555.
    ffff....ffff
    """)
# Load a level and remove the old sprites.
def loadLevel(levelNumber: number):
    global currentLevel, enemy, coin, heart, goal
    for oldEnemy in sprites.all_of_kind(SpriteKind.enemy):
        oldEnemy.destroy()
    for oldCoin in sprites.all_of_kind(SpriteKind.Coin):
        oldCoin.destroy()
    for oldHeart in sprites.all_of_kind(SpriteKind.Heart):
        oldHeart.destroy()
    for oldGoal in sprites.all_of_kind(SpriteKind.Goal):
        oldGoal.destroy()
    for oldShot in sprites.all_of_kind(SpriteKind.projectile):
        oldShot.destroy()
    currentLevel = levelNumber
    if levelNumber == 1:
        scene.set_background_color(9)
        tiles.set_tilemap(tiles.create_tilemap(hex("""
                    100008000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000010100000000000000000001010101010101010101010101010101
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . 2 2 . . . . . . . . .
                    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
                    """),
                [myTiles.tile0, sprites.builtin.brick],
                TileScale.SIXTEEN))
    elif levelNumber == 2:
        scene.set_background_color(8)
        tiles.set_tilemap(tiles.create_tilemap(hex("""
                    100008000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000100000000000000000000010100000101000000000001010101010101010101010101010101
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . 2 . . . . .
                    . . . . . 2 2 . . 2 2 . . . . .
                    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
                    """),
                [myTiles.tile0, sprites.builtin.ocean_depths0],
                TileScale.SIXTEEN))
    else:
        scene.set_background_color(2)
        tiles.set_tilemap(tiles.create_tilemap(hex("""
                    100008000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001000000010000000100000000000000010100000101000001000001010101010101010101010101010101
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . 2 . . . 2 . . . 2 . .
                    . . . . . 2 2 . . 2 2 . . 2 . .
                    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
                    """),
                [myTiles.tile0, sprites.builtin.ocean_depths3],
                TileScale.SIXTEEN))
    tiles.place_on_tile(bowser, tiles.get_tile_location(1, 6))
    bowser.vy = 0
    scene.camera_follow_sprite(bowser)
    # Create more enemies on harder levels.
    for index in range(levelNumber):
        enemy = sprites.create(img("""
                ..eeee..
                .eeeeee.
                ee1ee1ee
                eefeefee
                eeeeeeee
                .dddddd.
                .ff..ff.
                fff..fff
                """),
            SpriteKind.enemy)
        tiles.place_on_tile(enemy, tiles.get_tile_location(enemyColumns[index], 6))
        enemy.bottom = 112
        enemy.vx = -15 * levelNumber
        enemy.set_bounce_on_wall(True)
    # Randomly place three coins.
    for index2 in range(3):
        coin = sprites.create(img("""
                ..5555..
                .554455.
                55444455
                55455455
                55455455
                55444455
                .554455.
                ..5555..
                """),
            SpriteKind.Coin)
        tiles.place_on_tile(coin,
            tiles.get_tile_location(randint(2 + index2 * 4, 3 + index2 * 4), 5))
    # Create a heart that restores a life.
    heart = sprites.create(img("""
            .22..22.
            22222222
            22222222
            .222222.
            ..2222..
            ...22...
            """),
        SpriteKind.Heart)
    tiles.place_on_tile(heart, tiles.get_tile_location(14, 6))
    # Create the flag at the end of the level.
    goal = sprites.create(img("""
            17777777
            17777777
            177777..
            1777....
            1.......
            1.......
            1.......
            1.......
            1.......
            1.......
            111.....
            """),
        SpriteKind.Goal)
    tiles.place_on_tile(goal, tiles.get_tile_location(15, 6))
    # Use the list to set each level's timer.
    info.start_countdown(levelTimes[levelNumber - 1])
# Press A to jump.

def on_a_pressed():
    if bowser.is_hitting_tile(CollisionDirection.BOTTOM):
        bowser.vy = -280
    elif bowser.is_hitting_tile(CollisionDirection.LEFT):
        bowser.vy = -280
        bowser.vx = 100
    elif bowser.is_hitting_tile(CollisionDirection.RIGHT):
        bowser.vy = -280
        bowser.vx = -100
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

# Press B to shoot fireballs.

def on_b_pressed():
    global fireball, facingRight
    fireball = sprites.create_projectile_from_sprite(img("""
            ..244...
            .245542.
            24555542
            .245542.
            ..244...
            """),
        bowser,
        150,
        0)
    if not facingRight:
        fireball.vx = -150
controller.B.on_event(ControllerButtonEvent.PRESSED, on_b_pressed)

# Animate Bowser when walking.

def on_update_interval():
    global facingRight, walkingFrame
    if bowser.vx > 0:
        facingRight = True
    elif bowser.vx < 0:
        facingRight = False
    if bowser.vx != 0:
        if walkingFrame:
            bowser.set_image(walkingImage)
        else:
            bowser.set_image(standingImage)
        walkingFrame = not walkingFrame
    else:
        bowser.set_image(standingImage)
game.on_update_interval(150, on_update_interval)

# Coins increase the player's score.

def on_on_overlap(player, collectedCoin):
    collectedCoin.destroy()
    info.change_score_by(10)
sprites.on_overlap(SpriteKind.player, SpriteKind.Coin, on_on_overlap)

# Enemies remove one life.

def on_on_overlap2(player, hitEnemy):
    hitEnemy.destroy()
    info.change_life_by(-1)
    tiles.place_on_tile(bowser, tiles.get_tile_location(1, 6))
    bowser.vy = 0
sprites.on_overlap(SpriteKind.player, SpriteKind.enemy, on_on_overlap2)

# Fireballs defeat enemies.

def on_on_overlap3(shot, hitEnemy2):
    shot.destroy()
    hitEnemy2.destroy()
    info.change_score_by(20)
sprites.on_overlap(SpriteKind.projectile, SpriteKind.enemy, on_on_overlap3)

# Hearts restore a life.

def on_on_overlap4(player, collectedHeart):
    collectedHeart.destroy()
    info.change_life_by(1)
sprites.on_overlap(SpriteKind.player, SpriteKind.Heart, on_on_overlap4)

# The flag loads the next level or ends the game.

def on_on_overlap5(player, reachedGoal):
    reachedGoal.destroy()
    info.change_score_by(50)
    if currentLevel < 3:
        loadLevel(currentLevel + 1)
    else:
        game.game_over(True)
sprites.on_overlap(SpriteKind.player, SpriteKind.Goal, on_on_overlap5)

# Lose if time runs out.

def on_countdown_end():
    game.game_over(False)
info.on_countdown_end(on_countdown_end)

# Lose if all lives are gone.

def on_life_zero():
    game.game_over(False)
info.on_life_zero(on_life_zero)

# Start immediately without a black title screen.
bowser = sprites.create(standingImage, SpriteKind.player)
controller.move_sprite(bowser, 90, 0)
bowser.ay = 500
info.set_score(0)
info.set_life(3)
loadLevel(1)