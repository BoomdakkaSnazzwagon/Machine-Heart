from random import randrange
import string
import time
#weapons dictionary for access of weapon stats. follow the format of type, damage,
#shots (fired per turn) , accuracy (per shot in percentage), load (How many turns must pass before weapon can fire again)
#in that order. Last part is a description of the weapon for the user
#Light Weapons type 1
bigmachine_gun = {"name": "Machine Gun", "type": 1, "class": "Light" , "damage": 2, "shots": 4, "accuracy": 80, "load": 0, "load timer": 0, "range": 4, "details": "Straight, single barrel machine gun for a mech. Basic weapon."}
minigun = {"name": "Minigun", "type": 1, "class": "Light" , "damage": 3, "shots": 7, "accuracy": 55, "load": 0, "load timer": 0, "range": 4, "details": "Minigun suited for a mech. Faster rate of fire than a machine gun but less accurate."}
turret_cannon = {"name": "Cannon", "type": 1, "class": "Light" , "damage": 10, "shots": 1, "accuracy": 75, "load": 0, "load timer": 0, "range": 4, "details": "A cannon fitted onto a rotatable turret. Single shot but high damage."}
#Medium Weapons type 2
metal_slugga = {"name": "Slugga", "type": 2, "damage": 5, "class": "Medium" , "shots": 4, "accuracy": 55, "load": 0, "load timer": 0, "range": 4, "details": "High caliber minigun. Fire rate slightly lower but each shot packs a bigger punch."}
battlecannon = {"name": "Battle Cannon", "type": 2, "class": "Medium" , "damage": 20, "shots": 1, "accuracy": 65, "load": 2, "load timer": 0, "range": 3, "details": "Newer cannon model, made to be more effective against mechs."}
ap_cannon = {"name": "Armour-piercing Cannon", "type": 2, "class": "Medium" , "damage": 40, "shots": 1, "accuracy": 70, "load": 3, "load timer": 0, "range": 5, "details": "Cannon made to fire armour piercing rounds with greater accuracy than it's predecessors."}
#Heavy weapons type 3
multi_launcher = {"name": "Multi Launcher", "type": 3, "class": "Heavy" , "damage": 7, "shots": 15, "accuracy": 45, "load": 3, "load timer": 0, "range": 6, "details": "A turret that fires multiple small missiles at a small area."}
lightning_cannon = {"name": "Lightning Cannon", "type": 3, "class": "Heavy" , "damage": 20, "shots": 4, "accuracy": 50, "load": 2, "load timer": 0, "range": 3, "details": "A construct that draws power from the mechs engines to fire bolts of lightning."}
twin_cannon = {"name": "Dual Cannons", "type": 3, "class": "Heavy" , "damage": 10, "shots": 2, "accuracy": 65, "load": 2, "load timer": 0, "range": 4, "details": "Two cannons instead of 1. Longer reload and slightly lower accuracy made up by higher damage potential."}
#Below are the mech types from small to medium to large.
#stats listed are main health, leg health, weapon types and the corresponding amount the mech can hold, dodge, then additional
#ability trackers

#we start simple 3 weapons in each section and the 3 mech classes of small, medium and large.
small_mech = {"class": "small", "health": 100, "base health": 100, "light": 2, "medium": 1, "heavy": 0, "dodge": 20, "MP":10 , "position": 3, "weapon 1": "", "weapon 2": "", "weapon 3": ""}
med_mech = {"class": "medium", "health": 125, "base health": 125, "light": 1, "medium": 2, "heavy": 0, "dodge": 0, "MP":8 , "position": 3, "weapon 1": "", "weapon 2": "", "weapon 3": ""}
big_mech = {"class": "large", "health": 150, "base health": 150, "light": 0, "medium": 2, "heavy": 1, "dodge": -10, "MP":6 , "position": 3, "weapon 1": "", "weapon 2": "", "weapon 3": ""}
tutorial_bot = {"class": "small", "health": 100, "base health": 100, "light": 2, "medium": 1, "heavy": 0, "dodge": 20, "MP":8 , "position": 7, "weapon 1": minigun , "weapon 2": ap_cannon , "weapon 3": "", "moving": -1}
#weaponry index allows easy access to the weapon dictionaries above
storeroom = {"1": bigmachine_gun, "2": minigun, "3": turret_cannon, "4": metal_slugga, "5": battlecannon, "6": ap_cannon, "7": multi_launcher, "8": lightning_cannon, "9": twin_cannon}
#How game works.
# an array shows up like this [1, 2, 3, 4, 5]
# they represent elevation levels with 1 being the lowest and 5 the highest
# for each elevation above the opponent, the damage increases by 2:
# at elevation 4 & 5 if you or the opponent takes 13 or more damage you can get knocked down. to the nearest elevation level
# away from your opponent
#each turn you choose what weapon to use and where to shoot within the weapons avaliable range
#you can alternatively choose to move somewhere using your avalible movement points(MP)
#moving to a higher level requires certain movement points equal to the elevation number.
#If there is a higher elevation between you and your opponent that neither of you occupy, you shoot with an accuracy penalty
#as your shot is blocked

def battle_array():
    '''
    This function creates the battle field

    Returns a battle field array
    -------
    None.

    '''
    battleray = []
    print("Loading battle field state...")
    for x in range(10):
        battleray.append(randrange(1,5))
    print("battle field loaded, now showing arena state \n" + battleray)
    return battleray

def weapon_descript(weapon, number):
    '''
    Helps print weapons description and stats that the player should know.
    '''
    weapon_display = weapon
    number_display = number
    print("\n"+ str(number_display) +". " + weapon_display["name"])
    print("Description: " + str(weapon_display["details"]))
    print("Working Range: " + str(weapon_display["range"]-1))
    print("Damage: " + str(weapon_display["damage"]))
    print("Number of shots: " + str(weapon_display["shots"]))
    print("Chance to hit (per shot): " + str(weapon_display["accuracy"]))
    if weapon_display["load"] > 0:
        print("Load time: "+ str(weapon_display["load"]))
    return None


def slot_check(playmech, weapon_opt):
    '''
    Checks if your mech has the avaliable weapon slot. returns an ok or a no if not ok
    '''
    weapon_size = storeroom[weapon_opt]["type"]
    if weapon_size == 1 and playmech["light"] != 0:
        return "ok"
    if weapon_size == 2 and playmech["medium"] != 0:
        return "ok"
    if weapon_size == 3 and playmech["heavy"] != 0:
        return "ok"
    print("Oops, your weapon does not have the required weapon slot! Choose another weapon")
    return "no"

def valid_input(weapon_opt):
    '''
    Checks if your input is a valid weapon no. or not. returns a ok or no 
    '''
    counter = 0
    if weapon_opt == "" or weapon_opt == " ":
        print("please input an option!")
        return "no"
    for letter_check in string.ascii_lowercase:
        if weapon_opt == letter_check:
            print("Sorry that is not a valid weapon index! Please choose another one.")
            return "no"
    for letter_check in string.ascii_uppercase:
        if weapon_opt == letter_check:
            print("Sorry that is not a valid weapon index! Please choose another one.")
            return "no"
    for nums in [1,2,3,4,5,6,7,8,9]:
        if int(weapon_opt) == nums or weapon_opt == str(nums):
            break
        else:
            counter += 1
        if counter == 9:
            print("Sorry that is not a valid weapon index! Please choose another one.")
            return "no"
    return "ok"

def head_engineer(weapon_opt, playmech):
    '''
    This function is used to keep all the checks in one neat loop then returns weapon_opt that is a valid number and a weapon
    that can be equipped.
    '''
    report = 0
    while report == 0:
       check_valid = valid_input(weapon_opt)
       if check_valid == "ok":
           check_validslot = slot_check(playmech, weapon_opt)
           if check_validslot == "ok":
               break
       weapon_opt = input("Choose another weapon: ")
    return weapon_opt
       
def armoury(player_mech):
    '''
    This function takes in the player's mech choice and then allows the player to customise their mech with the weapons of
    their choice, when done it returns the completed version of the player's mech profile
    
    Parameters
    ----------
    player_mech : variable
        indicates the players choice of mech size
     

    Returns
    -------
    list

    '''
    playmech = player_mech
    if playmech["class"] == "small":
        print("\nAvaliable weapon slots \n Light Weaponry:", str(playmech["light"]) + "\n Medium Weaponry:", str(playmech["medium"]))
    elif playmech["class"] == "medium":
       print("Avaliable weapon slots \n Light Weaponry:", str(playmech["light"]) + "\n Medium Weaponry:", str(playmech["medium"]))
    else:
        print("Avaliable weapon slots \n Medium:", str(playmech["medium"]) + "\n Heavy Weaponry:", str(playmech["heavy"]))
    if playmech["light"] > 0:
        time.sleep(1.2)
        print("\nLIGHT WEAPONS---------------------------------------------")
        weapon_descript(bigmachine_gun, 1)
        time.sleep(1.2)
        weapon_descript(minigun, 2)
        time.sleep(1.2)
        weapon_descript(turret_cannon, 3)
    if playmech["medium"] > 0:
        time.sleep(1.2)
        print("\nMEDIUM WEAPONS---------------------------------------------")
        weapon_descript(metal_slugga, 4)
        time.sleep(1.2)
        weapon_descript(battlecannon, 5)
        time.sleep(1.2)
        weapon_descript(ap_cannon, 6)
    if playmech["heavy"] > 0:
        time.sleep(1.2)
        print("\nHEAVY WEAPONS---------------------------------------------")
        weapon_descript(multi_launcher,7)
        time.sleep(1.2)
        weapon_descript(lightning_cannon, 8)
        time.sleep(1.2)
        weapon_descript(twin_cannon, 9)
    while playmech["weapon 1"] == "" or playmech["weapon 2"] == "" or playmech["weapon 3"] == "":
        #This section shows the player the options of weapons avaliable to them. It does not show unequippable weapons
        print("\n Choose your weapon by inputting the weapon number on the side to equip it onto your mech.")
        weapon_opt = input("Weapon choice: ")
        weapon_opt = head_engineer(weapon_opt, playmech)
        #this portion manages the part of the playmech dict that tracks avaliable weapon slots
        if storeroom[weapon_opt]["type"] == 1:
            playmech["light"] -= 1
        elif storeroom[weapon_opt]["type"] == 2:
            playmech["medium"] -= 1
        else:
            playmech["heavy"] -= 1
        #this part manages putting the weapons into open weapon slots
        if playmech["weapon 1"] == "":
            del(playmech["weapon 1"])
            playmech["weapon 1"] = storeroom[weapon_opt]
            print(str(storeroom[weapon_opt]["name"]),  "has been successfully equipped")
        elif playmech["weapon 2"] == "":
            del(playmech["weapon 2"])
            playmech["weapon 2"] = storeroom[weapon_opt]
            print(str(storeroom[weapon_opt]["name"]),  "has been successfully equipped")
        else:
            del(playmech["weapon 3"])
            playmech["weapon 3"] = storeroom[weapon_opt]
            print(str(storeroom[weapon_opt]["name"]),  "has been successfully equipped")
    print("Mech is fully equipped. Directing to mission pod...")
    return playmech


def choice_check():
    '''
    Gets player to make a choice input and determines if the input is valid. 
    If not gets them to keep putting in an input until the input is a valid choice.
    '''
    choice = input("Would you like to move or fire your weapons? \n Move(m) or Fire(f): ")
    validity = 0
    
    while validity == 0:
        if choice == "m" or choice == "M":
            return choice
        elif choice == "f" or choice == "F":
            return choice
        else:
            print("Not a valid choice input! Type in either m to move or f to fire a weapon.")
            choice = input("Choose (m) or (f): ")
    return choice




def mover(field, playmech, enemy):
    '''
    returns the no. of spaces to move so that the position of the player can be adjusted. also checks if that position is occupied
    and if the player has the move points for it before returning the position to be moved at.
    '''
    print("Current Movement points avaliable: " + str(playmech["MP"]))
    movement = input("Choose a position to move to (Pick a number on the Positional Display row): ")
    if movement == "back":
        return "back"
    for valid_num in range(10):
        if movement == str(valid_num):
            if valid_movement(movement, playmech, enemy, field) == 0:
                return movement
            else:
                movement = mover(field, playmech, enemy)
                return movement
        elif valid_num == 9:
            print("Sorry that is not a valid position number. Refer to the numbers on the top array for reference to avaliable position numbers to input.")
            movement = mover(field, playmech, enemy)
            return movement


def valid_movement(movement, playmech, enemy, field):
    '''
    Checks if the position that the player wants to move to is free, occupied or simply not approachable due to their
    MP being too low.
    '''
    returnable = 0
    #this next part decides if the conditions for movement are valid
    while returnable == 0:
       
        #The next part that im adding will calcuate the total MP needed for moving across more than 1 tile.
        points_total = 0
        if int(movement) > playmech["position"]:
            for token in range( (int(playmech["position"])+1), (int(movement)+1)):
                 points_total += int(field[token])
        elif int(movement) < playmech["position"]:
            for token in range(int(movement), int(playmech["position"])):
                points_total += int(field[token])

        wrong_righter = 0
        if int(movement) == int(playmech["position"]) or int(movement) == int(enemy["position"]):
            if int(movement) == playmech["position"]:
                 print("You are already at that position!")
                 wrong_righter = 1
            elif int(movement) == enemy["position"]:
                 print("Sorry that position is already occupied!")
                 wrong_righter = 1
        elif playmech["MP"] < points_total:
            print("You don't have the required Movement Points to move there! Current Movement Points =", playmech["MP"])
            wrong_righter = 1
        if wrong_righter == 1:
            return 1
        elif wrong_righter == 0:
            return 0
            
def movement_option(playmech, field, enemy):
    '''
    This bad boy handles the movement of both enemy and your mech. It returns playmech or enemy with their new
    position number on the dictionary. It also minuses your movement points accordingly.
    '''
    leaver = 0
    board_state(playmech, enemy, field)
    mp_change = 0
    while leaver == 0:
        move_position = mover(field, playmech, enemy)
        if move_position == "back":
            break
        initial_position = playmech["position"]
        playmech["position"] = int(move_position)
        final_position = playmech["position"]
        if initial_position < final_position:
            if final_position - initial_position == 1:
                   mp_change = int(field[final_position])
                   print(mp_change)
            elif  final_position - initial_position != 1:
                for index in range( (initial_position+1) ,(final_position+1)):
                   mp_change += int(field[index])
                   print(mp_change)
        if initial_position > final_position:
            if initial_position - final_position == 1:
                mp_change = int(field[final_position])
                print(mp_change)
            elif initial_position - final_position != 1:
               for index in range(final_position , initial_position):
                  mp_change += int(field[index])
                  print(mp_change)
        
        playmech["MP"] -= mp_change
        # mp_used = int(field[mech["position"]])
        # playmech["MP"] -= move_and_points[1]
        print("\n Current board state:")
        board_state(playmech, enemy, field)
        print("\n Remaining Movement Points = "+ str(playmech["MP"]))
        
        if playmech["MP"] < int(field[(playmech["position"] - 1)]) or (playmech["position"] - 1) == enemy["position"]:
          if playmech["MP"] < int(field[(playmech["position"] + 1)]) or (playmech["position"] + 1) == enemy["position"]:
             print("No avaliable place to move to and not enough movement points left! Automatically ending turn...")
             return playmech
          else:
              pass

        passer_two = 0
        passer = 0 
        while passer == 0:
            question = input("Would you like to move again?(input Y/N) ")
            if question == "Y" or question == "y":
               passer = 1
            elif question == "N" or question == "n":
                passer_two = 1
                break
        if passer_two != 0:
            break
    return playmech


def weapon_option(playmech, enemy):
    '''
    This function manages the selection of which weapon to use from the players mech and informs if the weapon is
    currently in loading mode or has no valid targets.
    '''
    #this first part conalculates the distance between the enemy and your mech for the purpose of assessing whether your weapons are in range
    distance = int(abs(playmech["position"] - enemy["position"]) + 1)
    print("Mk-XI Duoculi spotter module reports target distance as "+ str(distance) + "tiles away.")
    print("Functioning weapons: ")
    if playmech["weapon 1"]["load timer"] == 0 and playmech["weapon 1"]["range"] >= distance:
         print("\n Weapon 1: " + str(playmech["weapon 1"]["name"]) + "\n Type: "+ str(playmech["weapon 1"]["class"]) + " \n Number of shots per attack: "+ str(playmech["weapon 1"]["shots"]) +" \n Chance to hit (each shot): "+ str(playmech["weapon 1"]["accuracy"]))
         if  playmech["weapon 1"]["load"] > 0:
            print(" Loading time: "+ str(playmech["weapon 1"]["load"]-1))
         else:
             print(" Loading time: "+ str(playmech["weapon 1"]["load"]))
         weapon_1 = 1
    else:
        if playmech["weapon 1"]["range"] < distance:
           print("\n Weapon 1: "+ str(playmech["weapon 1"]["name"]) + "\n Status: Distance from target exceeds operational range")
        elif int(playmech["weapon 1"]["load timer"]) != 0:
           print("\n Weapon 1: "+ str(playmech["weapon 1"]["name"]) + "\n Status: Weapon system reloading completes in "+ str(playmech["weapon 1"]["load timer"])+ " turns.")
        weapon_1 = 0
    
    if playmech["weapon 2"]["load timer"] == 0 and playmech["weapon 2"]["range"] >= distance:
         print("\n Weapon 2: " + str(playmech["weapon 2"]["name"]) + "\n Type: "+ str(playmech["weapon 2"]["class"])+ "\n Number of shots per attack: "+ str(playmech["weapon 2"]["shots"]) +"\n Chance to hit (each shot): "+ str(playmech["weapon 2"]["accuracy"]))
         if  playmech["weapon 2"]["load"] > 0:
            print(" Loading time: "+ str(playmech["weapon 2"]["load"]-1))
         else:
             print(" Loading time: "+ str(playmech["weapon 2"]["load"]))
         weapon_2 = 1
    else:
        if playmech["weapon 2"]["range"] < distance:
           print("\n Weapon 2: "+ str(playmech["weapon 2"]["name"]) + "\n Status: Distance from target exceeds operational range")
        elif playmech["weapon 2"]["load timer"] != 0:
           print("\n Weapon 2: "+ str(playmech["weapon 2"]["name"]) + "\n Status: Weapon system reloading completes in "+ str(playmech["weapon 2"]["load timer"])+ " turns.")
        weapon_2 = 0
        
    if playmech["weapon 3"]["load timer"] == 0 and playmech["weapon 3"]["range"] >= distance:
         print("\n Weapon 3: " + str(playmech["weapon 3"]["name"]) + " \n Type: "+ str(playmech["weapon 3"]["class"])+ "\n Number of shots per attack: "+ str(playmech["weapon 3"]["shots"]) +"\n Chance to hit (each shot): "+ str(playmech["weapon 3"]["accuracy"]))
         if  playmech["weapon 3"]["load"] > 0:
            print(" Loading time: "+ str(playmech["weapon 3"]["load"]-1))
         else:
             print(" Loading time: "+ str(playmech["weapon 3"]["load"]))
         weapon_3 = 1
    else:
        if playmech["weapon 3"]["range"] < distance:
           print("\n Weapon 3: "+ str(playmech["weapon 3"]["name"]) + " \n Status: Distance from target exceeds operational range")
        elif playmech["weapon 3"]["load timer"] != 0:
           print("\n Weapon 3: "+ str(playmech["weapon 3"]["name"]) + "\n Status: Weapon system reloading completes in "+ str(playmech["weapon 3"]["load timer"])+ " turns.")
        weapon_3 = 0

    #This next part will be the portion where players select their weapon to attack
    option = "valid"
    while option == "valid":
        passer = 0  
        choice = input("Select your weapon (Type in your weapon choice 1, 2 or 3): ")
        if choice == "1":
              if weapon_1 == 1:
                  return [playmech["weapon 1"], "weapon 1"]
              else:
                  print("This weapon is not avaliable for now! Choose another one!")
                  passer = 1
                  pass
        elif choice == "2":
              if weapon_2 == 1:
                  return [playmech["weapon 2"], "weapon 2"]
              else:
                  print("This weapon is not avaliable for now! Choose another one!")
                  passer = 1
                  pass
        elif choice == "3":
              if weapon_3 == 1:
                  return [playmech["weapon 3"], "weapon 3"]
              else:
                  print("This weapon is not avaliable for now! Choose another one!")
                  passer = 1
                  pass
          
        if passer == 1:
            pass
        else:
            print("\n Sorry that is not a valid weapon choice!")
            print("\n Choose 1,2 or 3")
              
    
def hit_scan(weapon_choice, playmech, enemy, field):
    '''
    finds a weapon's chance to hit and then generates a random number that determines if the weapon hits (affected by
    blocking terrain)
    RETURN
    a list with 2 smaller lists in it. Length of 1st list = number of shots and each 'slot' in the list is 0 for miss and 1 for hits. List will also
    2nd list includes the height advantage for damage calculation later
    '''
    hit_list = []
    #first we need to check if the enemy is blocked, this decides our visiblity penalty or lack of
    if playmech["position"] < enemy["position"]:
        if (enemy["position"] - 1) != playmech["position"]:
            if int(field[enemy["position"] - 1]) > enemy["position"]:
                terrain_block = int(field[enemy["position"] - 1]) - int(field[enemy["position"]])
            else:
                terrain_block = 0 
        else:
            terrain_block = 0
    else:
        if (enemy["position"] + 1) != playmech["position"]:
            if int(field[enemy["position"] + 1]) > enemy["position"]:
                terrain_block = int(field[enemy["position"] + 1]) - int(field[enemy["position"]])
            else:
                terrain_block = 0
        else:
            terrain_block = 0
    
    #next part factors terrain height (vs. that of the enemy) advantage. higher = bonus to hit and so on.
    height_diff = int(field[playmech["position"]]) - int(field[enemy["position"]])
    if height_diff > 0:
        height_bonus = height_diff
    else:
        height_bonus = 0
    
    #The real juice is calculating how much is needed to hit the target
    #Chance to hit = 100 - (Weapon base accuracy - height bonus*5 + terrain_block*10)
    hit_min = 100 - weapon_choice["accuracy"] - (height_bonus*5) + (terrain_block*10)
    
    #Now we calculate whether each shot hits
    no_of_shots = weapon_choice["shots"]
    for counter in range(no_of_shots):
        shot = randrange(0,100)
        if shot >= hit_min:
            hit_list += "1"
        else:
            hit_list += "0"
    return_list = [hit_list, height_bonus]
    return return_list
    
    
def weapon_damage(weapon_choice, playmech, enemy, field):
    '''
    This function manages the damage dealt by the player to the enemy by taking in the weapon used, the enemy which
    damage is to be dealt to and checks if the shot is affected by terrain factors (increased damage if higher elevation
    than opponent)
    '''
    hit_check = hit_scan(weapon_choice, playmech, enemy, field)
    hit_miss_list = hit_check[0]
    height_bonus = hit_check[1]
    damage = 0
    number_hits = 0
    for index in hit_miss_list:
        damage += int(index)*(weapon_choice["damage"]+(height_bonus))
        number_hits +=  int(index)
    enemy["health"] -= damage
    #this bottom part is for display purpose
    print("\n Observational report! An astounding", str(number_hits), "shots connected!")
    time.sleep(1)
    print("\n Enemy took "+ str(damage), "damage from our "+ weapon_choice["name"]+ "!")
    time.sleep(1.5)
    return enemy
    
    

def attack_function(playmech, enemy, field):
    '''
    This function manages the attacking option and encompasses the whole of it.
    '''
    weapon_choice = weapon_option(playmech, enemy)
    enemy = weapon_damage(weapon_choice[0], playmech, enemy, field)
    return [enemy, weapon_choice[1]]
    

def board_gen():
    '''
    

    Returns
    -------
    the battle field map. a list of numbers

    '''
    field = []
    for counter in range(10):
        adder = randrange(1,7)
        field.append(str(adder))
    return field
    
def board_state(playmech, enemy, field):
    '''
    displays the battle field and shows the positions of the players on the map.

    '''
    play_position = []
    for counter in range (10):
        if counter == playmech["position"]:
            play_position.append("P")
        elif counter == enemy["position"]:
            play_position.append("E")
        else:
            play_position.append(str(counter))
    print("Positional Display ",play_position)
    print("Field Level Display",field)
    return None
  
def enemy_selector():
    '''
    Just selects an enemy at random for you to fight. For now there are only two so jsut choose these two to play, tutorial bot and preliminary enemy bot

    '''
    tutorial_bot = {"class": "small", "health": 100, "base health": 100, "light": 2, "medium": 1, "heavy": 0, "dodge": 20, "MP":8 , "position": 7, "weapon 1": minigun , "weapon 2": ap_cannon , "weapon 3": "", "moving": -1}
    #enemy_bot = {"class": "small", "health": 100, "light": 2, "medium": 1, "heavy": 0, "dodge": 20, "MP":8 , "position": 3, "weapon 1": "", "weapon 2": "", "weapon 3": ""}    
    print("Pilot program. Tutorial bot selected \n")
    return tutorial_bot

def enemy_mind(enemy, playmech, field):
    '''
    This bad boy makes a decision! he decides what the enemy should do and how. Then it sends back "attack" or "move"
    if "move", it decides where. If "attack", what weapon to use.
    boils down to if enemy = in range attack. If no avaliable weapon move. If low health, seek cover and if high health
    attempt to take a vantage point.
    '''
    
    if enemy["position"] == enemy["moving"]:
        enemy["moving"] = -1
    if enemy["moving"] > -1:
        return "moving"
    
    weapon_choices = []
    choice = ""
    
    if (enemy["weapon 1"]["range"]-1) >= abs(enemy["position"]- playmech["position"]) and enemy["weapon 1"]["load timer"] == 0:
            weapon_choices += "1"
    if (enemy["weapon 2"]["range"]-1) >= abs(enemy["position"]- playmech["position"]) and enemy["weapon 2"]["load timer"] == 0:
            weapon_choices += "2"
    if enemy["weapon 3"] != "" and (enemy["weapon 3"]["range"]-1) >= abs(enemy["position"]- playmech["position"]):
        if enemy["weapon 3"]["load timer"] == 0:    
           weapon_choices += "3"
    

    if enemy["health"] <= ((3/10)*enemy["base health"]):
        weapons = [playmech["weapon 1"], playmech["weapon 2"], playmech["weapon 3"]]
        outrange_list = []
        for player_weapons in weapons:
            if player_weapons["range"] > enemy["weapon 1"]["range"]:
                outrange_list += "1"
            else: 
                outrange_list += "0"
            if player_weapons["range"] > enemy["weapon 2"]["range"]:
                outrange_list += "1"
            else:
                outrange_list += "0"
            if enemy["weapon 3"] == "":
                pass
            else:
                if player_weapons["range"] > enemy["weapon 3"]["range"]:
                    outrange_list += "1"
                else:
                    outrange_list += "0"
                    
        # outranged = 0
        #This part is what makes the enemy decide if it is not useful to run away
        # for number in outrange_list:
        #     print("passed")
        #     if number == "1":
        #         outranged += "1"
        multiple = 0
        if len(outrange_list) == 6:
            for runner in outrange_list:
                if enemy["weapon 1"]["range"] > abs(enemy["position"]- playmech["position"]) and enemy["weapon 1"]["load timer"] == 0:
                        return "attack"
                    
                if enemy["weapon 2"]["range"] > abs(enemy["position"]- playmech["position"]) and enemy["weapon 2"]["load timer"] == 0:
                        return "attack"
                    
                if enemy["weapon 3"] != "" and enemy["weapon 3"]["range"] > abs(enemy["position"]- playmech["position"]) and enemy["weapon 3"]["load timer"] == 0:
                        return "attack"
                if runner == "1":
                    multiple += 1
                if multiple == 2:
                    return "advance"
                
            if (len(field) - enemy["position"]) == 2:
                if field[(enemy["position"] + 1)] > field[enemy["position"]] and field[(enemy["position"] + 2)] > field[(enemy["position"] + 1)]:
                    return "attack"
            if (len(field) - enemy["position"]) == 1:
                    return "attack"

       
        #To simplify the work process and speed it up. I shall make all beginner enemy's have only 2 weapons
        # elif len(outrange_list) == 9:
        #     if outrange_list[0] == "1" and outrange_list[1] == "1" and outrange_list[3] == "1" and outrange_list[4] == "1" and outrange_list[6] == "1" and outrange_list[7] == "1":
        #             return "advance"
        # if (len(field) - enemy["position"]) == 2:
        #             if field[(enemy["position"] + 1)] > field[enemy["position"]] and field[(enemy["position"] + 2)] > field[(enemy["position"] + 1)]:
        #                 return "attack"
        # if (len(field) - enemy["position"]) == 1:
        #             if field[(enemy["position"] + 1)] > field[enemy["position"]]:
        #                 return "attack"
        # if (len(field) - enemy["position"]) == 0:
        #             return "attack"
        return "retreat"
    
    #This next part handles attacking
    if (enemy["weapon 1"]["range"]-1) >= abs(enemy["position"]- playmech["position"]) and enemy["weapon 1"]["load timer"] == 0:
            return "attack"
        
    elif (enemy["weapon 2"]["range"]-1) >= abs(enemy["position"]- playmech["position"]) and enemy["weapon 2"]["load timer"] == 0:
            return "attack"
        
    elif enemy["weapon 3"] != "" and (enemy["weapon 3"]["range"]-1) >= abs(enemy["position"]- playmech["position"]):
        if enemy["weapon 3"]["load timer"] == 0 :   
            return "attack"
    else:
        return "advance"
    
    
        
            
def enemy_attack_processor(enemy, playmech, field, option):
    '''
    processes enemy attack and the damage taken by the player by said attack
    '''
    #decide what weapon to use first. We decide by range, avaliability(is it loading?), then randomise it
    weapon_choices = []
    choice = ""
    
    if (enemy["weapon 1"]["range"]-1) >= abs(enemy["position"]- playmech["position"]) and enemy["weapon 1"]["load timer"] == 0:
            weapon_choices += "1"
    if (enemy["weapon 2"]["range"]-1) >= abs(enemy["position"]- playmech["position"]) and enemy["weapon 2"]["load timer"] == 0:
            weapon_choices += "2"
    if enemy["weapon 3"] != "" and (enemy["weapon 3"]["range"]-1) >= abs(enemy["position"]- playmech["position"]):
        if enemy["weapon 3"]["load timer"] == 0:    
           weapon_choices += "3"
    
    if len(weapon_choices) > 1:
        choice = randrange(1, len(weapon_choices))
    else:
        choice = int(weapon_choices[0])
    
    if choice == 1:
        weapon_used = enemy["weapon 1"]
    if choice == 2:
        weapon_used = enemy["weapon 2"]
    if choice == 3:
        weapon_used = enemy["weapon 3"]   
    
    hit_list = []
        #first we need to check if the enemy is blocked, this decides our visiblity penalty or lack of
    if enemy["position"] < playmech["position"]:
       if (playmech["position"] - 1) != enemy["position"]:
                if int(field[playmech["position"] - 1]) > playmech["position"]:
                    terrain_block = int(field[playmech["position"] - 1]) - int(field[playmech["position"]])
                else:
                    terrain_block = 0 
       else:
                terrain_block = 0
    else:
            if (playmech["position"] + 1) != enemy["position"]:
                if int(field[playmech["position"] + 1]) > playmech["position"]:
                    terrain_block = int(field[playmech["position"] + 1]) - int(field[playmech["position"]])
                else:
                    terrain_block = 0
            else:
                terrain_block = 0
        
        #next part factors terrain height (vs. that of the enemy) advantage. higher = bonus to hit and so on.
    height_diff = int(field[enemy["position"]]) - int(field[playmech["position"]])
    if height_diff > 0:
            height_bonus = height_diff
    else:
            height_bonus = 0
        
        # #The real juice is calculating how much is needed to hit the target
    # Chance to hit = 100 - (Weapon base accuracy - height bonus*5 + terrain_block*10)
    hit_min = 100 - weapon_used["accuracy"] - (height_bonus*5) + (terrain_block*10)
        
    #Now we calculate whether each shot hits
    no_of_shots = weapon_used["shots"]
    for counter in range(no_of_shots):
        shot = randrange(0,100)
        if shot >= hit_min:
                 hit_list += "1"
        else:
                 hit_list += "0"
        return_list = [hit_list, height_bonus]
        
    hit_miss_list = return_list[0]
    height_bonus = return_list[1]
    damage = 0
    number_hits = 0
    for index in hit_miss_list:
         damage += int(index)*(weapon_used["damage"]+(height_bonus))
         number_hits +=  int(index)
         # playmech["health"] -= damage
         #this bottom part is for display purpose
         
    print("Enemy mech is engaging us!")
    time.sleep(1)
    print("\n Damage report!", str(number_hits), "enemy shots connected!")
    time.sleep(1)
    print("\n We took "+ str(damage), "damage from the enemy's "+ weapon_used["name"]+ "!")
    time.sleep(1)
    playmech["health"] -= damage
    if weapon_used["load"] > 0:
        if choice == 1:
            enemy["weapon 1"]["load timer"] = weapon_used["load"]
        if choice == 2:
            enemy["weapon 2"]["load timer"] = weapon_used["load"]
        if choice == 3:
            enemy["weapon 3"]["load timer"] = weapon_used["load"]
        print("Enemy seems to be reloading their weapon! It looks like it'll take", str(weapon_used["load"]), "turns!")
        print(enemy)
    return [playmech, enemy]
        
        



                    
def enemy_movement_processor(enemy, playmech, field, option):
    '''
    '''
    mp_to_use = 0
    position_to_move = 0
    branch = 0
    #This next part takes in the spaces that the bot can move to. The main concern is whether these spaces are within 2 turns
    two_turns = enemy["MP"]*2
    move_forth = []
    mp_forth = []
    move_back = []
    mp_back = []
    forward_tiles = []
    mp_counter = int(two_turns)
    for counter in range(int(enemy["position"])):
        forward_tiles += field[counter]
        
    for number in range(-1 , -(enemy["position"]+1), -1):
        move_forth += str((number + enemy["position"]))
        mp_forth += forward_tiles[number]
        mp_counter -= int(mp_forth[-1])
        if mp_counter < 0:
            del(move_forth[0])
            del(mp_forth[0])
            break
        
    mp_counter = int(two_turns)
    for number in range((enemy["position"]+1), 10):
        move_back += str(number)
        mp_back += field[number]
        mp_counter -= int(field[number])
        if mp_counter < 0:
            del(move_back[-1])
            del(mp_back[-1])
            break
    
    #Must first settle if the bot is suppose to be moving or not
    if option == "moving":
        mp_to_use = enemy["MP"]
        position_to_move = enemy["moving"]
        if position_to_move > enemy["position"]:
            for tile in range(len(move_back)):
                mp_to_use -= int(mp_back[tile])
                enemy["position"] = int(move_back[tile])
                if mp_to_use < 0:
                    enemy["position"] = int(move_back[(tile - 1)])
                    return enemy
                elif enemy["position"] == position_to_move:
                    enemy["moving"] = -1
                    return enemy
                
    
           
        elif position_to_move < enemy["position"]:
            mp_to_use = enemy["MP"]
            position_to_move = enemy["moving"]
            for tile in range(len(move_forth)):
                mp_to_use += int(mp_forth[tile])
                enemy["position"] = int(move_forth[tile])
                if mp_to_use < 0:
                    enemy["position"] = int(move_forth[(tile -1)])
                    return enemy
                elif enemy["position"] == enemy["moving"]:
                    enemy["moving"] = -1
                    return enemy 
                

    #retreat option
    skipper = 0
    if option == "retreat":
        terrain_compare = []
        if playmech["position"] < enemy["position"]:
            for indexer in range(len(mp_back)):
                terrain_compare += mp_back[indexer]
                if len(terrain_compare) > 1:
                    if int(terrain_compare[-1]) > int(terrain_compare[-2]):
                        position_to_move = int(move_back[indexer])
                        skipper = 1
                elif len(terrain_compare) == 1:
                    position_to_move = int(move_back[0])
                    skipper = 1
            if skipper != 1: 
              choice = int(move_back[0])
              for remainder in terrain_compare:
                  if int(remainder) > choice:
                      choice = remainder
              position_to_move = int(choice)
            branch = 1
        
        else:
            skipper = 0
            for indexer_two in range(len(mp_forth)):
                terrain_compare += mp_forth[indexer_two]
                if len(terrain_compare) > 1:
                    if int(terrain_compare[indexer_two]) < int(terrain_compare[indexer_two - 1]):
                        position_to_move = int(move_forth[indexer_two])
                        skipper = 1
                elif len(terrain_compare) == 1:
                    position_to_move = int(move_forth[0])
                    skipper = 1
            #this is if there is no good nest position:
            if skipper != 1:  
               choice = int(move_forth[0])
               for remainder in terrain_compare:
                  if int(remainder) > choice:
                      choice = remainder
               position_to_move = int(choice)
            branch = 2
    
    #Next part decides how much MP is used and if a 2nd turn is needed to complete the decision
        if branch == 1:
          print(position_to_move, "position moving")
          for number in range(len(move_back)):
            mp_to_use += int(mp_back[number])
            if move_back[number] == position_to_move:
                enemy["position"] = int(position_to_move)
                print(position_to_move)
                return enemy
            elif mp_to_use > enemy["MP"]:
                enemy["moving"] = int(position_to_move)
                enemy["position"] = int(move_back[(number -1)])
                print(position_to_move)
                return enemy
        if branch == 2:
          print(position_to_move, "position moving")
          for number_two in range(len(move_forth)):
            mp_to_use += int(mp_forth[number_two])
            if move_forth[number_two] == position_to_move:
                enemy["position"] = int(position_to_move)
                return enemy
            elif mp_to_use > enemy["MP"]:
                enemy["moving"] = position_to_move
                enemy["position"] = int(move_forth[(number_two -1)])
                return enemy
    # move_forth = []
    # mp_forth = []
    # move_back = []
    # mp_back = []
    mp_counter = enemy["MP"]
    if option == "advance":
        if playmech["position"] < enemy["position"]:
            for step in range(len(move_forth)):
                mp_counter -= int(mp_forth[step])
                if mp_counter < 0:
                    enemy["position"] = int(move_forth[step - 1])
                    return enemy
                else:
                    pass
                if enemy["weapon 1"]["range"] == abs(enemy["position"]- playmech["position"]) and enemy["weapon 1"]["load timer"] <= 1:
                    enemy["position"] = int(move_forth[step])
                    return enemy
                elif enemy["weapon 2"]["range"] == abs(enemy["position"]- playmech["position"]) and enemy["weapon 2"]["load timer"] <= 1:
                    enemy["position"] = int(move_forth[step])
                    return enemy
                elif enemy["weapon 3"] != "":
                   if enemy["weapon 3"]["range"] == abs(enemy["position"]- playmech["position"]) and enemy["weapon 3"]["load timer"] <= 1:
                      enemy["position"] = int(move_forth[step])
                      return enemy
        elif enemy["position"] <  playmech["position"]:
            for step in range(len(move_back)):
                mp_counter -= int(mp_back[step])
                if mp_counter < 0:
                    enemy["position"] = move_back[step - 1]
                    return enemy
                else:
                    pass
                if enemy["weapon 1"]["range"] == abs(enemy["position"]- playmech["position"]) and enemy["weapon 1"]["load timer"] <= 1:
                    enemy["position"] = int(move_back[step])
                    return enemy
                elif enemy["weapon 2"]["range"] == abs(enemy["position"]- playmech["position"]) and enemy["weapon 2"]["load timer"] <= 1:
                    enemy["position"] = int(move_back[step])
                    return enemy
                elif enemy["weapon 3"] != "":
                   if enemy["weapon 3"]["range"] == abs(enemy["position"]- playmech["position"]) and enemy["weapon 3"]["load timer"] <= 1:
                      enemy["position"] = int(move_back[step])
                      return enemy
                
            
        

        

def main_combat(playmech):
    '''
    Parameters
    ----------
    playmech : TYPE
        DESCRIPTION: Just the players mech stats

    
    Returns NONE
    -------
    This function is the bulk of the game

    '''
    turn_total = 0
    playmech = playmech
    enemy = enemy_selector()
    field = board_gen()
    board_state(playmech, enemy, field)
    
    while enemy["health"] > 0 and playmech["health"] > 0:
        time.sleep(1.2)
        print("Your Turn")
        board_state(playmech, enemy, field)
        print("T U R N _ R E P O R T")
        if playmech["health"] <= (0.25*playmech["base health"]):
            print("Warning!! Structural integrity critical!!")
        print("Current Mech Structural Integrity:", str(int(playmech["health"]*10000/playmech["base health"])/100)+ "%")
        time.sleep(0.8)
        #This part does the turn start things. Re do the numbers of what needs to be reset and counters
        turn_total += 1
        
        if playmech["class"] == "small":
            mp_restorer = 8 - playmech["MP"]
            playmech["MP"] += mp_restorer
        elif playmech["class"] == "medium":
            mp_restorer = 6 - playmech["MP"]
            playmech["MP"] += mp_restorer
        elif playmech["class"] == "large":
            mp_restorer = 5 - playmech["MP"]
            playmech["MP"] += mp_restorer
            
        if playmech["weapon 1"]["load timer"] > 0:
            playmech["weapon 1"]["load timer"] -= 1
        if playmech["weapon 2"]["load timer"] > 0:
            playmech["weapon 2"]["load timer"] -= 1
        if playmech["weapon 3"]["load timer"] > 0:
            playmech["weapon 3"]["load timer"] -= 1
        
        #players turn opens up here
        print("__________________________________________________________________________")
        user_input = choice_check()
        
        if user_input == "f" or user_input == "F":
            
            if playmech["weapon 1"]["range"] <= abs(playmech["position"]-enemy["position"]) or playmech["weapon 1"]["load timer"] > 0:
                
                if playmech["weapon 2"]["range"] <= abs(playmech["position"]-enemy["position"]) or playmech["weapon 2"]["load timer"] > 0:
                    
                    if playmech["weapon 3"]["range"] <= abs(playmech["position"]-enemy["position"]) or playmech["weapon 3"]["load timer"] > 0:
                        print("You have no available weapons!")
                        user_input = "m"
                        
                    else:
                       enemy_loadtimer_return = attack_function(playmech, enemy, field)
                       #The enemy status and the load timer increase is sorted down here
                       enemy = enemy_loadtimer_return[0]
                       playmech[enemy_loadtimer_return[1]]["load timer"] += playmech[enemy_loadtimer_return[1]]["load"]
                       
                else:
                   enemy_loadtimer_return = attack_function(playmech, enemy, field)
                   #The enemy status and the load timer increase is sorted down here
                   enemy = enemy_loadtimer_return[0]
                   playmech[enemy_loadtimer_return[1]]["load timer"] += playmech[enemy_loadtimer_return[1]]["load"]
            
            else:
               enemy_loadtimer_return = attack_function(playmech, enemy, field)
               #The enemy status and the load timer increase is sorted down here
               enemy = enemy_loadtimer_return[0]
               playmech[enemy_loadtimer_return[1]]["load timer"] += playmech[enemy_loadtimer_return[1]]["load"]
                        
            
            
        if user_input == "m" or user_input == "M":
            playmech = movement_option(playmech, field, enemy)

            
        time.sleep(1)
        board_state(playmech, enemy, field)
        time.sleep(1)
        print("Turn ended")
        
        time.sleep(1)
        #This next part handles the enemy turn
        if enemy["health"] <= 0:
            break
        

        
        print("Enemy's Turn")
        if enemy["weapon 1"]["load timer"] > 0:
            enemy["weapon 1"]["load timer"] -= 1
        if enemy["weapon 2"]["load timer"] > 0:
            enemy["weapon 2"]["load timer"] -= 1
        if enemy["weapon 3"] != "":
            if enemy["weapon 3"]["load timer"] > 0:
               enemy["weapon 3"]["load timer"] -= 1
            
        option = enemy_mind(enemy, playmech, field)
        # if option == "advance" or option == "retreat":
        #     enemy = enemy_movement_processor(enemy, playmech, field, option)
        #     print("\n Enemy Mech has shifted position!")
        #     time.sleep(0.8)
        #     board_state(playmech, enemy, field)
        if option == "attack":
            returned_list = enemy_attack_processor(enemy, playmech, field, option)
            playmech = returned_list[0]
            enemy = returned_list[1]
        if option == "advance" or option == "retreat":
            enemy = enemy_movement_processor(enemy, playmech, field, option)
            print("\n Enemy Mech has shifted position!")
            time.sleep(0.8)
            board_state(playmech, enemy, field)
        
        turn_total += 1
        
    mech_serial = ""
    #This is after the game, the results
    if playmech["health"] <=0:
        for x in range(4):
            serial = randrange(1,9)
            mech_serial += str(serial)
        print("\n -----------------------------FIELD REPORT-----------------------------")
        print("Subject: Mech unit", mech_serial + "\nLocation: 236-alpha-zeta \nStatus: Felled in combat by Raptor-class Mech")
        return "Game Over"
    
    if enemy["health"] <= 0:
        for x in range(4):
            serial = randrange(1,9)
            mech_serial += str(serial)
        print("\n -----------------------------FIELD REPORT-----------------------------")
        print("Enemy Mech felled \n Turns taken: ", turn_total)
        points_total = enemy["base health"]* (1/turn_total)
        return points_total
    

def valid_input_mech(mech_opt):
    '''
    Checks if your input is a valid weapon no. or not. returns a ok or no 
    '''
    counter = 0
    if mech_opt == "" or mech_opt == " ":
        print("please input an option!")
        return "no"
    for letter_check in string.ascii_lowercase:
        if mech_opt == letter_check:
            print("Sorry that is not a valid mech index! Please choose another one.")
            return "no"
    for letter_check in string.ascii_uppercase:
        if mech_opt == letter_check:
            print("Sorry that is not a valid mech index! Please choose another one.")
            return "no"
    for nums in [1,2,3]:
        if int(mech_opt) == nums or mech_opt == str(nums):
            break
        else:
            counter += 1
        if counter == 3:
            print("Sorry that is not a valid mech index! Please choose another one.")
            return "no"
    return "ok"

def mech_choosing(small_mech, med_mech, big_mech):
    '''
    This function helps the player to choose their mech size.
    '''
    print("Greetings fledgling pilot, before you are sent to combat you've got to choose the size of your mech \n")
    print(" 1. Small Mech \n  Lowest in health and weapons aren't as powerful. However, it's weapons are reliable and allows the mech consistent firepower.")
    print("\n 2. Medium Mech \n  Moderate amount of health. Possesses both light and medium weapons. Balanced in firepower and survivability.")
    print("\n 3. Large Mech \n  Largest amount of health. Able to equip the heaviest weapons but struggles to sustain fire.")
    print("\nChoose your mech size.")
    mech_opt = input("Select 1 ,2 or 3: ")
    check = valid_input_mech(mech_opt)
    while check == "no":
        print("\nChoose your mech size.")
        mech_opt = input("Select 1 ,2 or 3: ")
        check = valid_input_mech(mech_opt)
    if mech_opt == "1":
        return small_mech 
    if mech_opt == "2":
        return med_mech 
    if mech_opt == "3":
        return big_mech 
    print("\n Mech selected... redirecting")
        
 
playmech = mech_choosing(small_mech, med_mech, big_mech)
playmech = armoury(playmech)
print("Score:", int(main_combat(playmech)))
#Need to test the main combat function to make sure it works as of 10/1/2023
# field = board_gen()
# playmech = small_mech
# playmech = armoury()
# main_combat(playmech)
# enemy = enemy_selector()
# print(enemy)
# playmech["weapon 1"] = bigmachine_gun
# playmech["weapon 2"] = bigmachine_gun
# playmech["weapon 3"] = bigmachine_gun
# enemy["health"] = 10
# enemy["position"] = 9
# playmech["position"] = 8
# option = enemy_mind(enemy, playmech, field)
# print("option", option)
# board_state(playmech, enemy, field)
# # enemy = enemy_movement_processor(enemy, playmech, field, option)
# returned_list = enemy_attack_processor(enemy, playmech, field, option)
# playmech = returned_list[0]
# enemy = returned_list[1]
# print("player hp =", playmech["health"])
# board_state(playmech, enemy, field)
# print(enemy["position"])

# option = enemy_mind(enemy, playmech, field)
# print(option)
# enemy = enemy_movement_processor(enemy, playmech, field, option)
# board_state(playmech, enemy, field)

# enemy = attack_function(playmech, enemy, field)
#to test movement function
# playmech = movement_option(playmech, field, enemy)

#This bottom part is to display the Machine Heart title screen
# from IPython.display import Image, display
# display(Image(filename="C:/Users/akoh1/OneDrive/Desktop/Lessons/Python work/MechHeart.jpg"))