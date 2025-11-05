# Import Necessary Libraries
import pygame  

# Initialize required modules
pygame.init()  

# Setup window geometry
screen = pygame.display.set_mode((400, 500))  
pygame.display.set_caption("My First Pygame Screen")

# Create a loop to run till the game is quit by the user
done = False  
  
while not done:  
    # Clear the event queue
    for event in pygame.event.get():  
        if event.type == pygame.QUIT:  
            done = True  # this will exit the loop safely

    # Fill the screen with a color (optional)
    screen.fill((0, 150, 255))  # light blue background

    # Make the changes visible
    pygame.display.flip()  

# Quit pygame properly after loop ends
pygame.quit()
