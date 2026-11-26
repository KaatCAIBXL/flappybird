import random
import pygame

pygame.init()


GROND_HOOGTE = 60
BREEDTE = 800
HOOGTE = 600
VOGEL_X = 160
VOGEL_GROOTTE = 18
PIJP_BREEDTE = 70
PIJP_GAT = 175

scherm = pygame.display.set_mode((BREEDTE, HOOGTE))
pygame.display.set_caption("Flappy Bird") #Text/ titel tevoorschijn laten komen
klok = pygame.time.Clock()
lettertype = pygame.font.Font(None, 40) #keuze lettertype, ernaast is grootte
klein_lettertype = pygame.font.Font(None, 28)

HEMEL = (120, 195, 255)
GROEN = (45, 170, 75)
DONKERGROEN = (30, 130, 55)
GEEL = (255, 220, 40)
WIT = (255, 255, 255)
ZWART = (30, 30, 30)

NIEUWE_PIJP = pygame.USEREVENT + 1


def maak_pijp(x=BREEDTE):
    gat_boven = random.randint(100, HOOGTE - GROND_HOOGTE - PIJP_GAT - 50)
    return {
        "boven": pygame.Rect(x, 0, PIJP_BREEDTE, gat_boven),
        "onder": pygame.Rect(x, gat_boven + PIJP_GAT, PIJP_BREEDTE, HOOGTE - GROND_HOOGTE - (gat_boven + PIJP_GAT),
        ),
        "geteld": False,
    }


def teken_pijp(pijp):
    pygame.draw.rect(scherm, GROEN, pijp["boven"])
    pygame.draw.rect(scherm, GROEN, pijp["onder"])
    pygame.draw.rect(
        scherm,
        DONKERGROEN,
        (pijp["boven"].x - 5, pijp["boven"].bottom - 18, PIJP_BREEDTE + 10, 18),
    )
    pygame.draw.rect(
        scherm,
        DONKERGROEN,
        (pijp["onder"].x - 5, pijp["onder"].top, PIJP_BREEDTE + 10, 18),
    )


def teken_tekst(tekst, lettertype, kleur, y):
    afbeelding = lettertype.render(tekst, True, kleur)
    scherm.blit(afbeelding, afbeelding.get_rect(center=(BREEDTE // 2, y)))


vogel_y = HOOGTE // 2
vogel_snelheid = 0
zwaartekracht = 0.45
springkracht = -8.5
pijpen = []
punten = 0
game_over = False
game_started = False
aan = True

while aan:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            aan = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                if not game_started:
                    game_started = True
                    pijpen.append(maak_pijp(BREEDTE - 250))
                    pygame.time.set_timer(NIEUWE_PIJP, 1500)
                vogel_snelheid = springkracht
            elif event.key == pygame.K_r and game_over: #'druk op R om opnieuw te spelen' 
                vogel_y = HOOGTE // 2
                vogel_snelheid = 0
                pijpen = []
                punten = 0
                game_over = False
                game_started = False
                pygame.time.set_timer(NIEUWE_PIJP, 0)

        if event.type == NIEUWE_PIJP and game_started and not game_over: #als het nog niet game over is en het spel start, nieuwe pijp
            pijpen.append(maak_pijp())

    if game_started and not game_over: #als spel is gestart en het is nog niet game over, kan je de vogel laten bewegen 
        vogel_snelheid += zwaartekracht
        vogel_y += vogel_snelheid #vogelsnijlheid is hoeveel hij omhoog gaat
        vogel_rechthoek = pygame.Rect( #dit is de vogel die beweegt 
            VOGEL_X - VOGEL_GROOTTE,
            int(vogel_y) - VOGEL_GROOTTE,
            VOGEL_GROOTTE * 2,
            VOGEL_GROOTTE * 2,
        )

        for pijp in pijpen:
            pijp["boven"].x -= 4 #de pijpen die naar links bewegen
            pijp["onder"].x -= 4

            if not pijp["geteld"] and pijp["boven"].right < VOGEL_X: #als de vogel voorbij pijp is komt er een punt bij 
                punten += 1
                pijp["geteld"] = True

            #de vogel moet tussen de bovenst en onderste pijpen blijven

            if vogel_rechthoek.colliderect(pijp["boven"]) or vogel_rechthoek.colliderect(pijp["onder"]): #als tussen boven en onder
                game_over = True

        pijpen = [pijp for pijp in pijpen if pijp["boven"].right > 0]

        if vogel_y - VOGEL_GROOTTE < 0 or vogel_y + VOGEL_GROOTTE >= HOOGTE - GROND_HOOGTE:
            game_over = True

        if game_over:
            pygame.time.set_timer(NIEUWE_PIJP, 0)

    scherm.fill(HEMEL)

    for pijp in pijpen:
        teken_pijp(pijp)

    pygame.draw.rect(scherm, (220, 190, 110), (0, HOOGTE - GROND_HOOGTE, BREEDTE, GROND_HOOGTE))
    pygame.draw.rect(scherm, GROEN, (0, HOOGTE - GROND_HOOGTE, BREEDTE, 12))

    #vogel tekenen 
    pygame.draw.circle(scherm, GEEL, (VOGEL_X, int(vogel_y)), VOGEL_GROOTTE)
    pygame.draw.circle(scherm, WIT, (VOGEL_X + 7, int(vogel_y) - 6), 6)
    pygame.draw.circle(scherm, ZWART, (VOGEL_X + 9, int(vogel_y) - 6), 3)
    pygame.draw.polygon(
        scherm,
        (255, 130, 40),
        [(VOGEL_X + 15, int(vogel_y)), (VOGEL_X + 28, int(vogel_y) + 4), (VOGEL_X + 15, int(vogel_y) + 8)],
    )

    teken_tekst(str(punten), lettertype, WIT, 50)

    if game_over:
        teken_tekst("Game over!", lettertype, WIT, HOOGTE // 2 - 20)
        teken_tekst("Druk op R om opnieuw te spelen", klein_lettertype, WIT, HOOGTE // 2 + 20)
    elif not game_started:
        teken_tekst("Druk op spatie om te starten", klein_lettertype, WIT, HOOGTE - 25)
    else:
        teken_tekst("Druk op spatie om te vliegen", klein_lettertype, WIT, HOOGTE - 25)

    pygame.display.flip()
    klok.tick(60)

pygame.quit()
