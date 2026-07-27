import random

playerHP = 0
enemyHp = 0

def attackPokemon(name, myMoves, wildPokemon, enemyMoves):
    global playerHP, enemyHp

    myMove = ""
    while myMove not in myMoves:
        print("Possible moves: ", myMoves)
        response = input("Enter a move: ")
        if response not in myMoves:
            print("Invalid Input, ", myMove)
        else:
            myMove = response

    enemyMove = random.choice(enemyMoves)

    speed = random.random()

    if speed > 0.5: # You go first
        print("{} moves quickly to attack first.".format(name))
        damage = random.randint(10,45)
        enemyHp -= damage
        print("Your {} does {} damage.".format(myMove, damage))
        if enemyHp > 0:
            damage = random.randint(10, 45)
            playerHP -= damage
            print("The wild {} does {} damage with {}.".format(wildPokemon, damage, enemyMove))

    else: # Enemy goes first
        print("{} moves quickly to attack first.".format(wildPokemon))
        damage = random.randint(10, 45)
        playerHP -= damage
        print("The wild {} does {} damage with {}.".format(wildPokemon, damage, enemyMove))
        if playerHP > 0:
            damage = random.randint(10, 45)
            enemyHp -= damage
            print("Your {} does {} damage.".format(myMove, damage))

    if playerHP <= 0:
        print("Your pokemon has fainted")
        return False
    elif enemyHp <= 0:
        print("The wild pokemon has fainted")
        return False

    print("{} has {} HP left".format(name, playerHP))
    print("Wild {} has {} HP left\n".format(wildPokemon, enemyHp))
    return True
