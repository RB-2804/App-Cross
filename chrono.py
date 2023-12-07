import pygame
import pygame.freetype

def main():
    global tps
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.time.Clock()
    font = pygame.freetype.SysFont(None, 34)
    font.origin = True

    running = False
    depart_ticks = 0
    tps = 0

    while True:
        screen.fill(pygame.Color('grey12'))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    running = not running
                    if running:
                        depart_ticks = pygame.time.get_ticks() - tps
                if event.key == pygame.K_r and running != True:
                    running = False
                    depart_ticks = 0
                    tps = 0
        if running:
            ticks = pygame.time.get_ticks() - depart_ticks
            tps = ticks
        else:
            ticks = tps

        millis = ticks % 1000
        seconds = int(ticks / 1000 % 60)
        minutes = int(ticks / 60000 % 24)
        chrono = '{minutes:02d}:{seconds:02d}:{millis:02d}'.format(minutes=minutes, millis=millis, seconds=seconds)
        font.render_to(screen, (100, 100), chrono, pygame.Color('dodgerblue'))
        pygame.display.flip()
        clock.tick(60)

if __name__ == '__main__':
    main()
