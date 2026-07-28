import time

import minescript as m

tempX, tempY, tempZ = [round(cord) for cord in m.player_position()]

running = True
standartY = tempY

def checkIfHoldingSword(inv):
    for slot in inv:
        if slot.item == "minecraft:diamond_sword" and slot.selected == True:
            return True
        else:
            return False
    return False

def main():
    while running:
        inv = m.player_inventory()
        
        x, y, z = [round(cord) for cord in m.player_position()]
        
        isHoldingSword = checkIfHoldingSword(inv)
                
        x, y, z = m.player_position()
        x, y, z = int(x), int(y), int(z)
        
        if y > standartY or not isHoldingSword:
            if not isHoldingSword:
                m.echo("Sword is not equipped!")
            else:
                m.echo("Player jumped or smth.")
            
            m.echo("Break!")
            break
        
        m.player_press_attack(True)
        m.player_press_attack(False)
        
        time.sleep(0.05)
        

main()