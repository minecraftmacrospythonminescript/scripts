import time

import minescript as m


positions = [[79.7, 93, -6.3], [8.3, 93, -6.7]]
orientX = -180
orientY = 10


state = 0 # 0 ist anfang zu ende, 1 ist von ende zu anfang

isFarming = False


def rotateSlowly(rotateAmount : int, steps : int = 20, delay : float = 0.02):
    currentYaw, currentPitch = m.player_orientation()
    
    diff = (rotateAmount - currentYaw + 180) % 360 - 180
    stepSize = diff / steps
    
    for _ in range(steps):
        currentYaw += stepSize
        m.player_set_orientation(currentYaw, orientY)
        time.sleep(delay)


def isHoldingHoe(inv):
    for slot in inv:
        if slot.item == "minecraft:diamond_hoe" and slot.selected == True:
            return True
    return False

def walkAndPick(standardY):
    x, y, z = [int(cord) for cord in m.player_position()]
    
    if y > standardY:
        m.echo("Y is bigger than standardY")
        return False
    elif y < standardY:
        m.echo("Y is lower than standardY")
        return False
    elif not isHoldingHoe(m.player_inventory()):
        m.echo("Player not holding hoe")
        return False
    
    global isFarming
    if not isFarming:
        isFarming = True
    
    m.player_press_attack(True)
    m.player_press_forward(True)
    m.player_press_right(True)

    
    while True:
        x, y, z = [int(cord) for cord in m.player_position()]
        if y > standardY or y < standardY or not isHoldingHoe(m.player_inventory()): return False
        
        #m.echo(f"{x}, {y}, {z}, \n {int(positions[state][0])}, {int(positions[state][1])}, {int(positions[state][2])}")
        if x == int(positions[state][0]) and y == int(positions[state][1]) and z == int(positions[state][2]):
            endAllInputs()
            
            return True
        time.sleep(0.1)


def endAllInputs():
    m.player_press_attack(False)
    m.player_press_forward(False)
    m.player_press_right(False)


def run():
    global isFarming, state
    
    m.execute("is warp start_nether")
    m.player_inventory_select_slot(0)
    time.sleep(0.5)
    m.player_press_attack(True)
    m.player_press_attack(False)
    time.sleep(0.5)
    
    
    tempX, tempY, tempZ = [round(cord) for cord in m.player_position()]

    running = True
    standardY = tempY
    
    
    while running:
        inv = m.player_inventory()
        
        x, y, z = [round(cord) for cord in m.player_position()]
        
        
        if y > standardY or y < standardY or not isHoldingHoe(inv):
            m.echo("Break!")
            endAllInputs()
            
            break
        
        if not isFarming:
            if state == 0:
                rotateSlowly(orientX, 35)
                success = walkAndPick(standardY)
                if success:
                    state = 1
                    isFarming = False
                else:
                    endAllInputs()
                    m.echo("Error while trying to execute.")
                    break
            elif state == 1:
                rotateSlowly(orientX + 180, 35)
                success = walkAndPick(standardY)
                if success:
                    state = 0
                    isFarming = False
                else:
                    endAllInputs()
                    m.echo("Error while trying to execute.")
                    break
            
        endAllInputs()
        time.sleep(2)

time.sleep(1)
run()