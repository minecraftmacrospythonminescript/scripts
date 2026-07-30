import time
import re
import threading
import random

import minescript as m

running = True

def checkIfHoldingSword(inv):
    for slot in inv:
        if slot.item == "minecraft:diamond_sword" and slot.selected == True:
            return True
    return False

def checkBreak():
    isHoldingSword = checkIfHoldingSword(m.player_inventory())
    if not isHoldingSword:
        m.echo("Sword is not equipped!")
        
        m.echo("Break!")
        endAllInputs()
        return False
    return True

def endAllInputs():
    m.player_press_attack(False)
    m.player_press_forward(False)
    m.player_press_right(False)
    m.player_press_left(False)
    m.player_press_jump(False)

def randomNumb():
    return random.randint(0, 2)

def walkDir():
    while running:
        dir = randomNumb()
        jump = randomNumb()
        
        if jump < 1:
            m.player_press_jump(True)
            m.player_press_jump(False)
        
        if dir < 1:
            m.player_press_left(True)
            time.sleep(random.uniform(0.2, 1))
            m.player_press_left(False)
        else:
            m.player_press_right(True)
            time.sleep(random.uniform(0.2, 1))
            m.player_press_right(False)
        time.sleep(random.uniform(0.5, 15))
    endAllInputs()



def main():
    global running
    attackRange = 2
    thread = threading.Thread(target=walkDir, daemon=True)
    thread.start()
    
    #m.execute("is warp test")
    
    Tx, Ty, Tz = [round(cord) for cord in m.player_position()]
    
    while running:
        x, y, z = [round(cord) for cord in m.player_position()]
        
        if not checkBreak():
            running = False
            break
            
        #m.echo(f"Start: {Ty}, Now: {y}")
        if (y > (Ty + 2)) or (y < (Ty - 2)):
            m.echo("PPos Y-Val changed dramastically.")
            #m.execute("is warp test")
            #endAllInputs()
            #running = False
            #break
        
        for e in m.entities():
            if e.type == "entity.minecraft.wither_skeleton":
                #print(f"pos: {e.position}")

                match = re.search(r"\d+", e.name)
                if not match: continue
                amount = int(match.group())
                
                
                if amount > 800:
                    m.player_look_at(e.position[0], e.position[1] + 2, e.position[2])
                    if m.player_get_targeted_entity(attackRange):
                        m.player_press_attack(True)
                        m.player_press_attack(False)
                    else:
                        endTime = time.time() + 2
                        while time.time() < endTime and not m.player_get_targeted_entity(attackRange):
                            if not checkBreak():
                                running = False
                                break
                            
                            m.player_look_at(e.position[0], e.position[1] + 2, e.position[2])
                            m.player_press_forward(True)
                            time.sleep(0.01)
                        endAllInputs()
        
        time.sleep(0.05)
        
main()