import replit
import time
import random

validAttacks = ["1","2","3"]
blockableAttacks = ["Attack","AttackL","AttackR","SwingL","SwingR"]
chargeAttacks = ["Charge","ChargeL","ChargeR"]

#Player:
#Block - Prevents damage this turn 
#SwingL - Deals damage this turn, blocks enemy AttackR and 2x damage
#SwingR - Deals damage this turn, blocks enemy AttackL and 2x damage

#Enemy
#Block - Prevents damage this turn
#Attack - Deals damage this turn
#AttackL - Deals damage this turn
#AttackR - Deals damage this turn
#Pierce - Deals damage this turn, overwrites player Block
#Charge - Locks in Attack next turn
#ChargeL - Locks in AttackL next turn
#ChargeR - Locks in AttackR next turn

#Player chooses an attack
def pickPlayerAttack():
  choice = ""
  print("\u001b[36mChoose your next move:\n\u001b[32m1) \u001b[34mSwing from the left.\n\u001b[32m2) \u001b[34mSwing from the right.\n\u001b[32m3) \u001b[34mDefend.\u001b[0m")
  while choice not in validAttacks:
    choice = input()
    if choice not in validAttacks:
      print("\u001b[31mPlease enter a choice 1-3.")
  if choice == "1":
    print("\u001b[34mYou swing your attack from your left.\u001b[0m")
    return "SwingL"
  if choice == "2":
    print("\u001b[34mYou swing your attack from your right.\u001b[0m")
    return "SwingR"
  if choice == "3":
    print("\u001b[34mYou prepare to block for an incoming attack.\u001b[0m")
    return "Block"
    




#Randomly picks an enemy attack
def pickEnemyAttack(encounter):
  choice = random.choice(encounter["attacks"])
  return choice

def tellEnemyAttack(choice,encounter):
  if choice == "Block":
    print("\u001b[32m" + encounter["name"] + " braces for impact.\u001b[0m")
  if choice == "AttackL":
    print("\u001b[32m" + encounter["name"] + " attacks from their left.\u001b[0m")
  if choice == "AttackR":
    print("\u001b[32m" + encounter["name"] + " attacks from their right.\u001b[0m")
  if choice == "Attack":
    print("\u001b[32m" + encounter["name"] + " attacks head-on.\u001b[0m")
  if choice == "Pierce":
    print("\u001b[32m" + encounter["name"] + " rams right into you.\u001b[0m")
  if choice == "ChargeL":
    print("\u001b[32m" + encounter["name"] + " looks towards their left.\u001b[0m")
  if choice == "ChargeR":
    print("\u001b[32m" + encounter["name"] + " looks towards their right.\u001b[0m")
  if choice == "Charge":
    print("\u001b[32m" + encounter["name"] + " looks straight at you.\u001b[0m")
  
  


#Starts the fight
def startFight(encounter,health):
  #Battle preparation
  turn = 0
  playerHealth = health
  enemyHealth = encounter["hp"]
  enemyAttack = ""
  replit.clear()
  print("     \u001b[31m" + encounter["name"] + " picks a fight with you!\u001b[0m")
  time.sleep(1)
  replit.clear()

  #Turn loop
  while (enemyHealth) > 0 and (playerHealth > 0):
    #Prepare the turn
    replit.clear()
    turn += 1;
    blocked = 0
    print("\u001b[34mYou-" + str(playerHealth) + "HP  \u001b[31mVS  \u001b[32m" +encounter["name"] + "-" + str(enemyHealth) + "HP\u001b[0m")
    #Player pick phase
    playerAttack = pickPlayerAttack()
    #Enemy pick phase
    if enemyAttack == "":
      enemyAttack = pickEnemyAttack(encounter)
    tellEnemyAttack(enemyAttack,encounter)
    time.sleep(1)
    print("\n")
    #Logic behind what happens during attacks
    #Block attacks
    if(playerAttack == "Block" and enemyAttack == "Block"):
      print("\u001b[36mBoth parties block! Nothing happens!\u001b[0m")
      blocked = 1
    elif(playerAttack == "Block" and enemyAttack in blockableAttacks):
      print("\u001b[34mYou block the " +encounter["name"] + "'s attack!\u001b[0m")
      blocked = 1
    elif(enemyAttack == "Block" and playerAttack in blockableAttacks):
      print("\u001b[32m" + encounter["name"] + " blocks your attack!\u001b[0m")
      blocked = 1
    #Player damage
    if(blocked == 0):
      if(playerAttack == "SwingL"):
        if(enemyAttack == "AttackR"):
          print("\u001b[34mYou countered the enemy! " + encounter["name"] + " takes 2 damage!\u001b[0m")
          enemyHealth -= 2
          blocked = 1
        else:
          print("\u001b[34mYou strike the enemy! " + encounter["name"] + " takes 1 damage!\u001b[0m")
          enemyHealth -= 1
      if(playerAttack == "SwingR"):
        if(enemyAttack == "AttackL"):
          print("\u001b[34mYou countered the enemy! " + encounter["name"] + " takes 2 damage!\u001b[0m")
          enemyHealth -= 2
          blocked = 1
        else:
          print("\u001b[34mYou strike the enemy! " + encounter["name"] + " takes 1 damage!\u001b[0m")
          enemyHealth -= 1
    #Enemy damage
    if(blocked == 0):
      if(enemyAttack == "AttackL"):
        print("\u001b[32mThe enemy hits you from the right! You take " + str(encounter["damage"]) + " damage!\u001b[0m")
        playerHealth -= encounter["damage"]
      if(enemyAttack == "AttackR"):
        print("\u001b[32mThe enemy hits you from the left! You take " + str(encounter["damage"]) + " damage!\u001b[0m")
        playerHealth -= encounter["damage"]
      if(enemyAttack == "Attack"):
        print("\u001b[32mThe enemy hits you head on! You take " + str(encounter["damage"]) + " damage!\u001b[0m")
        playerHealth -= encounter["damage"]
      if(enemyAttack == "Pierce"):
        print("\u001b[32mThe enemy hits you in your core! You take " + str(encounter["damage"]) + " damage!\u001b[0m")
        playerHealth -= encounter["damage"]
    
    #Enemy charges
    if(enemyAttack == "Charge"):
      enemyAttack = "Attack"
    elif(enemyAttack == "ChargeL"):
      enemyAttack = "AttackL"
    elif(enemyAttack == "ChargeR"):
      enemyAttack = "AttackR"
    else:
      enemyAttack = ""
    time.sleep(1)

  #You lose...
  if playerHealth <= 0:
    return 0
  #You win!
  if enemyHealth <= 0:
    return health