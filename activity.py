import random, pygame, time

#setup pygame window
pygame.init()
screen_size = (800, 600) # (Width, Height)
screen = pygame.display.set_mode(screen_size) # makes the screen
pygame.display.set_caption("Square")  # window caption

# square stuff
square_position = [400,300, 50, 50] # (x, y) of the square
square_color = (0, 0, 255) #red square

#gameloop
start_time = time.time()
duration = 0.25
running =  True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                square_position[1] -= 10
            elif event.key == pygame.K_s:
                square_position[1] += 10
            if event.key == pygame.K_a:
                square_position[0] -= 10
            elif event.key == pygame.K_d:
                square_position[0] += 10


        #check if duration
        current_time = time.time()
        if current_time - start_time >= duration:
            start_time = current_time
            red_primary = random.randint(0,255)
            green_primary = random.randint(0,255)
            blue_primary = random.randint(0,255)
            square_color = (red_primary, green_primary, blue_primary)

            # square_position[2] = random.randint(10,100)
            # square_position[3] = square_position[2]





#draw the square
    pygame.draw.rect(screen, square_color, square_position)
    pygame.display.update()
