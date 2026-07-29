import time
import threading
import re

import minescript as m

tempX, tempY, tempZ = [round(cord) for cord in m.player_position()]

running = True
standardY = tempY

def checkIfHoldingRod(inv):
    for slot in inv:
        if slot.item == "minecraft:fishing_rod" and slot.selected == True:
            return True
    return False

def checkIfTurbo():
    with m.EventQueue() as q:
        q.register_chat_listener()
        while True:
            try:
                evt = q.get()
                if evt.type == m.EventType.CHAT:
                    match = re.search(r"\d+", evt.message)
                    if match and ("Tool" in evt.message and "Turbo" in evt.message):
                        sek = int(match.group())
                        activateTurbo(sek)
            except:
                print("Brokennn")


def activateTurbo(sek: int):
    endTime = time.time() + (sek - 0.7)
    while time.time() < endTime:
        m.player_press_use(True)
        time.sleep(0.042)
        m.player_press_use(False)

def run():
    #m.execute("is warp fishing")
    time.sleep(1.0)
    
    threading.Thread(target=checkIfTurbo, daemon=True).start()
    
    while running:
        inv = m.player_inventory()
        
        if not checkIfHoldingRod(inv):
            m.echo("Rod not equipped!")
            break
        
        bobber_found = False

        for e in m.entities():
            if e.type == "entity.minecraft.fishing_bobber":
                bobber_found = True
                
                if e.position[1] <= 102.7 and e.velocity[1] <= -0.099:
                    m.player_press_use(True)
                    time.sleep(0.1)
                    m.player_press_use(False)
                    
                    #time.sleep(0.5)
                    
                    #m.player_press_use(True)
                    #time.sleep(0.1)
                    #m.player_press_use(False)
                    
                    time.sleep(1.0)
                    break
        if not bobber_found:
            m.player_press_use(True)
            time.sleep(0.1)
            m.player_press_use(False)
            time.sleep(0.75)
        
        time.sleep(0.1)

run()