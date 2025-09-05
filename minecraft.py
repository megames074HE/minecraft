from random import randint
import time
import subprocess

name = input("Skriv ditt namn: ") # spelarens namn

while True: 

    player_life = 100 # spelarens hälsa

    zombie_life = 100 # zombies hälsa
    while player_life > 0 or zombie_life > 0:
        player_life -= randint(1,10)
        zombie_life -= randint(1,10)
        print(f"{name} life: {player_life}")
        print(f"Zombie life: {zombie_life}")
        if player_life <= 0:
            print("Du vann it tyvärr")
            chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
            url = "https://media1.tenor.com/m/sH4zwGuGFc8AAAAd/clash-royale-crying.gif"
            proc = subprocess.Popen([chrome_path, url]) # öppnar gif i chrome
            time.sleep(2)
            proc.terminate()
            
        elif zombie_life <= 0:
            print(f"Du vann {name}!")
            chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
            url = "https://media.tenor.com/R_M90toyOCkAAAAj/hehe-haha-clash-royale.gif"
            proc = subprocess.Popen([chrome_path, url]) # öppnar gif i chrome
            time.sleep(2)
            proc.terminate()


