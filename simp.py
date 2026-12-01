import pygame,math
from pygame.locals import*
from pygame import mixer
mixer.init()
pygame.init()

screen= pygame.display.set_mode((1200,600))

fon= pygame.font.SysFont('Arial',60)
fon.set_underline(True)
Tit= fon.render('Atom Simulation!',True,(31, 81, 255))
Titr= Tit.get_rect()
Titr.center= ((200,25))
scale = 10**(13)
rm=0.529*(10**(-10))
def csh(n,m=0):
    while n>0:
        x=2*((m+1)**2)
        m+=1
        n-=x
    return m

def pc(m,an):
    n=an
    l=[]
    xc=1
    for i in range(1,m+1):
        x=2*(i**2)
        if n==0:
            return l
        elif n>x:
            o=2*math.pi/x
            n-=x
        else:
            o=2*math.pi/n
            n=0
        for j in range(x):
            if xc>an:
                return l
            xc+=1
            l.append(j*o)
    return l

def main():
    an=36
    m=csh(an)
    charge=0
    c=1
    n=0
    l=pc(m,an)
    loop=True
    fps=10
    chn=0
    while loop:
        n=0
        screen.fill((0,0,0))
        screen.blit(Tit,Titr)
        pygame.draw.circle(screen,(0,150,255),(600,325),1)
        for i in range(m):
            r=rm*(((i+1)**2)/an)
            r*=scale
            pygame.draw.circle(screen,(255,255,255),(600,325),r,1)
            w=15.91*(an/r**3)**(1/2)
            oi=w/fps
            for j in range(2*(i+1)**2):
                if n<an:
                    l[n]+=oi
                    pygame.draw.circle(screen,(255,150,150),(600+r*math.cos(l[n]),325+r*math.sin(l[n])),3)
                    n+=1
                else:
                    break
        for event in pygame.event.get():
            if event.type== QUIT:
                pygame.quit()
                exit()
        pygame.display.update()
        pygame.time.Clock().tick(60)

main()