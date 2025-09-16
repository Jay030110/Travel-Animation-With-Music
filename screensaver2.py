import pygame
import time


pygame.init()
pygame.mixer.init()
width=800
height=600
display=pygame.display.set_mode((width,height))
pygame.display.set_caption("Around The World")


i1=pygame.image.load("travel animation/travel1.jpg")
travel_sound=pygame.mixer.Sound("travel animation/Luke-Bergs-Island(chosic.com).mp3")


run=True
while run:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit()
            run=False

    font=pygame.font.SysFont("Baguet Script", 40)
    text1=font.render("Taj Mahel , Aagra", True , "light blue")
    display.blit(i1,(0,0))
    display.blit(text1,(40,0))
    travel_sound.play()
    pygame.display.update()
    time.sleep(5)




    i2=pygame.image.load("travel animation/travel2.jpg")
    font2=pygame.font.SysFont("Baguet Script", 40)
    text2=font.render("Eifel Tower , Paris", True , "red")
    display.blit(i2,(0,0))
    display.blit(text2,(40,0))
    pygame.display.update()
    time.sleep(3)




    i3=pygame.image.load("travel animation/travel3.jpeg")
    font3=pygame.font.SysFont("Baguet Script", 40)
    text3=font.render("Norway", True , "orange")
    display.blit(i3,(0,0))
    display.blit(text3,(40,0))
    pygame.display.update()
    time.sleep(3)



    i4=pygame.image.load("travel animation/Spain.jpeg")
    font4=pygame.font.SysFont("Baguet Script", 40)
    text4=font.render("Spain", True , "orange")
    display.blit(i4,(0,0))
    display.blit(text4,(40,0))
    pygame.display.update()
    time.sleep(3)


    i5=pygame.image.load("travel animation/australia.jpg")
    font5=pygame.font.SysFont("Baguet Script", 40)
    text5=font.render("Australia", True , "pink")
    display.blit(i5,(0,0))
    display.blit(text5,(40,0))
    pygame.display.update()
    time.sleep(3)

    i6=pygame.image.load("travel animation/Canada.jpeg")
    font6=pygame.font.SysFont("Baguet Script", 40)
    text6=font.render("Canada", True , " green")
    display.blit(i6,(0,0))
    display.blit(text6,(40,0))
    pygame.display.update()
    time.sleep(3)

    i7=pygame.image.load("travel animation/GREECE.jpg")
    font7=pygame.font.SysFont("Baguet Script", 40)
    text7=font.render("Mykonos , Greece", True , "white")
    display.blit(i7,(0,0))
    display.blit(text7,(40,0))
    pygame.display.update()
    time.sleep(3)
