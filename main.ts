namespace SpriteKind {
    export const Coin = SpriteKind.create()
    export const Heart = SpriteKind.create()
    export const Goal = SpriteKind.create()
}

namespace myTiles {
    //% blockIdentity=images._tile
    export const tile0 = img`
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
    `
}

let currentLevel = 1
let levelTimes = [60, 50, 40]
let enemyColumns = [3, 7, 11]
let facingRight = true
let walkingFrame = false

let bowser: Sprite = null
let enemy: Sprite = null
let coin: Sprite = null
let heart: Sprite = null
let goal: Sprite = null
let fireball: Sprite = null

let standingImage = img`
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
`

let walkingImage = img`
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
`

// Load a level and remove the old sprites.
function loadLevel(levelNumber: number) {

    for (let oldEnemy of sprites.allOfKind(SpriteKind.Enemy)) {
        oldEnemy.destroy()
    }

    for (let oldCoin of sprites.allOfKind(SpriteKind.Coin)) {
        oldCoin.destroy()
    }

    for (let oldHeart of sprites.allOfKind(SpriteKind.Heart)) {
        oldHeart.destroy()
    }

    for (let oldGoal of sprites.allOfKind(SpriteKind.Goal)) {
        oldGoal.destroy()
    }

    for (let oldShot of sprites.allOfKind(SpriteKind.Projectile)) {
        oldShot.destroy()
    }

    currentLevel = levelNumber

    if (levelNumber == 1) {
        scene.setBackgroundColor(9)

        tiles.setTilemap(tiles.createTilemap(
            hex`100008000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000010100000000000000000001010101010101010101010101010101`,
            img`
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . 2 2 . . . . . . . . .
                2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
            `,
            [myTiles.tile0, sprites.builtin.brick],
            TileScale.Sixteen
        ))

    } else if (levelNumber == 2) {

        scene.setBackgroundColor(8)

        tiles.setTilemap(tiles.createTilemap(
            hex`100008000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000100000000000000000000010100000101000000000001010101010101010101010101010101`,
            img`
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . 2 . . . . .
                . . . . . 2 2 . . 2 2 . . . . .
                2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
            `,
            [myTiles.tile0, sprites.builtin.oceanDepths0],
            TileScale.Sixteen
        ))

    } else {

        scene.setBackgroundColor(2)

        tiles.setTilemap(tiles.createTilemap(
            hex`100008000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001000000010000000100000000000000010100000101000001000001010101010101010101010101010101`,
            img`
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . 2 . . . 2 . . . 2 . .
                . . . . . 2 2 . . 2 2 . . 2 . .
                2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
            `,
            [myTiles.tile0, sprites.builtin.oceanDepths3],
            TileScale.Sixteen
        ))
    }

    tiles.placeOnTile(bowser, tiles.getTileLocation(1, 6))
    bowser.vy = 0

    scene.cameraFollowSprite(bowser)

    // Create more enemies on harder levels.
    for (let index = 0; index < levelNumber; index++) {

        enemy = sprites.create(img`
            ..eeee..
            .eeeeee.
            ee1ee1ee
            eefeefee
            eeeeeeee
            .dddddd.
            .ff..ff.
            fff..fff
        `, SpriteKind.Enemy)

        tiles.placeOnTile(
            enemy,
            tiles.getTileLocation(enemyColumns[index], 6)
        )

        enemy.bottom = 112
        enemy.vx = -15 * levelNumber
        enemy.setBounceOnWall(true)
    }

    // Randomly place three coins.
    for (let index = 0; index < 3; index++) {

        coin = sprites.create(img`
            ..5555..
            .554455.
            55444455
            55455455
            55455455
            55444455
            .554455.
            ..5555..
        `, SpriteKind.Coin)

        tiles.placeOnTile(
            coin,
            tiles.getTileLocation(
                randint(2 + index * 4, 3 + index * 4),
                5
            )
        )
    }

    // Create a heart that restores a life.
    heart = sprites.create(img`
        .22..22.
        22222222
        22222222
        .222222.
        ..2222..
        ...22...
    `, SpriteKind.Heart)

    tiles.placeOnTile(
        heart,
        tiles.getTileLocation(14, 6)
    )

    // Create the flag at the end of the level.
    goal = sprites.create(img`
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
    `, SpriteKind.Goal)

    tiles.placeOnTile(
        goal,
        tiles.getTileLocation(15, 6)
    )

    // Use the list to set each level's timer.
    info.startCountdown(levelTimes[levelNumber - 1])
}

// Press A to jump.
controller.A.onEvent(
    ControllerButtonEvent.Pressed,
    function () {

        if (bowser.isHittingTile(CollisionDirection.Bottom)) {

            bowser.vy = -280

        } else if (bowser.isHittingTile(CollisionDirection.Left)) {

            bowser.vy = -280
            bowser.vx = 100

        } else if (bowser.isHittingTile(CollisionDirection.Right)) {

            bowser.vy = -280
            bowser.vx = -100
        }
    }
)

// Press B to shoot fireballs.
controller.B.onEvent(
    ControllerButtonEvent.Pressed,
    function () {

        fireball = sprites.createProjectileFromSprite(img`
            ..244...
            .245542.
            24555542
            .245542.
            ..244...
        `, bowser, 150, 0)

        if (!facingRight) {
            fireball.vx = -150
        }
    }
)

// Animate Bowser when walking.
game.onUpdateInterval(150, function () {

    if (bowser.vx > 0) {
        facingRight = true

    } else if (bowser.vx < 0) {
        facingRight = false
    }

    if (bowser.vx != 0) {

        if (walkingFrame) {
            bowser.setImage(walkingImage)

        } else {
            bowser.setImage(standingImage)
        }

        walkingFrame = !walkingFrame

    } else {

        bowser.setImage(standingImage)
    }
})

// Coins increase the player's score.
sprites.onOverlap(
    SpriteKind.Player,
    SpriteKind.Coin,
    function (player, collectedCoin) {

        collectedCoin.destroy()
        info.changeScoreBy(10)
    }
)

// Enemies remove one life.
sprites.onOverlap(
    SpriteKind.Player,
    SpriteKind.Enemy,
    function (player, hitEnemy) {

        hitEnemy.destroy()
        info.changeLifeBy(-1)

        tiles.placeOnTile(
            bowser,
            tiles.getTileLocation(1, 6)
        )

        bowser.vy = 0
    }
)

// Fireballs defeat enemies.
sprites.onOverlap(
    SpriteKind.Projectile,
    SpriteKind.Enemy,
    function (shot, hitEnemy) {

        shot.destroy()
        hitEnemy.destroy()
        info.changeScoreBy(20)
    }
)

// Hearts restore a life.
sprites.onOverlap(
    SpriteKind.Player,
    SpriteKind.Heart,
    function (player, collectedHeart) {

        collectedHeart.destroy()
        info.changeLifeBy(1)
    }
)

// The flag loads the next level or ends the game.
sprites.onOverlap(
    SpriteKind.Player,
    SpriteKind.Goal,
    function (player, reachedGoal) {

        reachedGoal.destroy()
        info.changeScoreBy(50)

        if (currentLevel < 3) {
            loadLevel(currentLevel + 1)

        } else {
            game.gameOver(true)
        }
    }
)

// Lose if time runs out.
info.onCountdownEnd(function () {
    game.gameOver(false)
})

// Lose if all lives are gone.
info.onLifeZero(function () {
    game.gameOver(false)
})

// Start immediately without a black title screen.
bowser = sprites.create(standingImage, SpriteKind.Player)

controller.moveSprite(bowser, 90, 0)

bowser.ay = 500

info.setScore(0)
info.setLife(3)

loadLevel(1)