import pygame
import os
import datetime
now = datetime.datetime.now()


my_images = {}
def get_image(path):
        global my_images
        image = my_images.get(path)
        if image == None:
                canonicalized_path = path.replace('/', os.sep).replace('\\', os.sep)
                print(canonicalized_path)
                image = pygame.image.load(canonicalized_path)
                my_images[path] = image
        return image

pygame.init()
screen = pygame.display.set_mode((600, 600))
done = False

fps = 1000
clock = pygame.time.Clock()
WHITE = (255,255,255)

while not done:
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    done = True
        
        h = now.hour
        if h> 11:
                h -= 12
        m = now.minute
        screen.fill((255, 255, 255))

        cl =get_image('images/clock.jpg')
        f = get_image('images/first.png')
        s = get_image('images/second.png')

        w, h = f.get_size()
        box = [pygame.math.Vector2(p) for p in [(0, 0), (w, 0), (w, -h), (0, -h)]]
        box_rotate = [p.rotate(30*h + 0.5*m) for p in box]
        min_box = (min(box_rotate, key=lambda p: p[0])[0], min(box_rotate, key=lambda p: p[1])[1])
        max_box = (max(box_rotate, key=lambda p: p[0])[0], max(box_rotate, key=lambda p: p[1])[1])

        origin = (min_box[0], max_box[1])

        rtd_f = pygame.transform.rotate(f, 30*h + 0.5*m)
        rtd_s = pygame.transform.rotate(s, 6*m)
        
        screen.blit( cl ,(70, 70))
        screen.blit( rtd_f , origin)
        screen.blit( rtd_s ,(19, 21))

        #origin = (pos[0] + min_box[0], pos[1] - max_box[1])
        #rtd_f = pygame.transform.rotate(f, angle)
        #screen.blit(rotated_image, origin)
        
        pygame.display.flip()
        clock.tick(fps)