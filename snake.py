import pygame
import random
import time
pygame.init()
pygame.font.init()

#create window
pygame.display.set_caption("Snake")
HEIGHT = 500
WIDTH = 500
WINDOW = pygame.display.set_mode((WIDTH,HEIGHT))
FPS = 15

#player characteristics 
OBJECT_WIDTH = 10
OBJECT_HEIGHT = 10
SNAKE_VEL = 10

def music(song):
    pygame.mixer.music.load(song)
    pygame.mixer.music.play(-1)

def game_over(score):
    #stops music to play game over sound then plays background music again
    pygame.mixer.music.stop()
    go_sound = pygame.mixer.Sound("gameover.wav")
    pygame.mixer.Sound.play(go_sound)
    pygame.time.delay(4000)
    music("backgroundm.wav")
    #creates and generates all the text seen by the user
    GOFONT = pygame.font.SysFont("times new roman", 20)
    go_text = GOFONT.render(f"You scored {score} points!", 1, "white")
    WINDOW.blit(go_text, ((WIDTH - go_text.get_width()) / 2, (HEIGHT - go_text.get_height()) / 2))
    again_text = GOFONT.render(f"Want to play again? Press the spacebar to rematch", 1, "white")
    WINDOW.blit(again_text, ((WIDTH - again_text.get_width()) / 2, ((HEIGHT - go_text.get_height()) / 2) + again_text.get_height()))
    pygame.display.update()
    #waits for the user to decide if they want to play again or quit
    waiting_for_input = True
    while waiting_for_input:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    pygame.mixer.music.stop()
                    play_snake()
                    waiting_for_input = False
            elif event.type == pygame.QUIT:
                pygame.quit()

def play_snake():
    #starts background music
    music("backgroundm.wav")
    #create neccessary variables
    run = True
    fruit_eaten = False
    score = 0
    snake_position = [50,50]
    snake_body = [[snake_position[0], snake_position[1]]]

    fruit_position = [random.randrange(1,WIDTH//10) * 10,
                  random.randrange(1,HEIGHT//10) * 10]

    direction = None
    now_going = None
    #create a clock object
    clock = pygame.time.Clock()
    #game loop
    while run:
        #controls how fast the loop/game is
        clock.tick(FPS)
        #checks for user input
        for event in pygame.event.get():
            #breaks the loop if the user clicks the 'x'
            if event.type == pygame.QUIT:
                run = False
                break
            #checks if the user hit an arrow or 'wasd' key
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP or event.key == pygame.K_w:
                    now_going = 'UP'
                if event.key == pygame.K_DOWN or event.key == pygame.K_s:
                    now_going = 'DOWN'
                if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    now_going = 'LEFT'
                if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    now_going = 'RIGHT'
        #checks that the user isn't trying to go in the opposite direction
        if now_going == 'UP' and direction != 'DOWN':
            direction = 'UP'
        elif now_going == 'DOWN' and direction != 'UP':
            direction = 'DOWN'
        elif now_going == 'LEFT' and direction != 'RIGHT':
            direction = 'LEFT'
        elif now_going == 'RIGHT' and direction != 'LEFT':
            direction = 'RIGHT'
        #modifys the direction of the snake from player input
        if direction == 'UP':
            snake_position[1] -= SNAKE_VEL
        elif direction == 'DOWN':
            snake_position[1] += SNAKE_VEL
        elif direction == 'LEFT':
            snake_position[0] -= SNAKE_VEL
        elif direction == 'RIGHT':
            snake_position[0] += SNAKE_VEL
        #inserts the current position of the snake into the snake_body list at 0 (the head)
        snake_body.insert(0,list(snake_position))
        #if the snake gets the fruit, the score is incremented
        if snake_position[0] == fruit_position[0] and snake_position[1] == fruit_position[1]:
            fruit_eaten = True
            score += 1
        #if the snake does not get the fruit, then the last position in the snake_body list needs to be removed bc it has not grown 
        else:
            snake_body.pop()
        #creates the position for another fruit if there is not currently one available
        if fruit_eaten == True:
            fruit_position = [random.randrange(1,WIDTH//10) * 10,
                              random.randrange(1,HEIGHT//10) * 10]
            fruit_eaten = False
        #starts a new canvas    
        WINDOW.fill("black")
        #draws all of the positions of the snake from the list of its positions
        for pos in snake_body:
            pygame.draw.rect(WINDOW, "green", pygame.Rect(pos[0], pos[1], OBJECT_WIDTH, OBJECT_HEIGHT))
            pygame.draw.rect(WINDOW, "white", pygame.Rect(fruit_position[0], fruit_position[1], OBJECT_WIDTH, OBJECT_HEIGHT))
        #ends the game if the player goes out of bounds
        if snake_position[0] < 0 or snake_position[0] > WIDTH - OBJECT_WIDTH:
            game_over(score)
        if snake_position[1] < 0 or snake_position[1] > HEIGHT - OBJECT_HEIGHT:
            game_over(score)
        #ends the game if the player runs into itself
        for part in snake_body[1:]:
            if part[0] == snake_position[0] and part[1] == snake_position[1]:
                game_over(score)
        #refreshes the playing window
        pygame.display.update()
play_snake()