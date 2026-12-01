import pygame,math
from pygame.locals import*
from pygame import mixer
mixer.init()
pygame.init()

screen= pygame.display.set_mode((1200,600))

fon= pygame.font.SysFont('Arial',60)
fon.set_underline(True)
fo= pygame.font.SysFont('Arial',20)
fo.set_italic(True)
Tit= fon.render('Atom Simulation!',True,(31, 81, 255))
Titr= Tit.get_rect()
Titr.center= ((200,25))
ant=fo.render('Antomic Number:',True,(50,205,50))
antr=ant.get_rect()
antr.center=((983,38))
cnt=fo.render('Charge:',True,(50,205,50))
cntr=cnt.get_rect()
cntr.center=((1018,78))
fpt=fo.render('Tick:',True,(50,205,50))
fptr=fpt.get_rect()
fptr.center=((1028,118))
sct=fo.render('Scale(10^):',True,(50,205,50))
sctr=sct.get_rect()
sctr.center=((1013,158))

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

def main(scale):
    an=36
    m=csh(an)
    charge=0
    c=1
    n=0
    l=pc(m,an)
    loop=True
    fps=10
    anr=pygame.Rect(1050,30,75,20)
    cnr=pygame.Rect(1050,70,75,20)
    fpr=pygame.Rect(1050,110,75,20)
    scr=pygame.Rect(1050,150,75,20)
    ani=False
    cni=False
    fpi=False
    sci=False
    txt=""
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
                if n<an-charge:
                    l[n]+=oi
                    pygame.draw.circle(screen,(255,150,150),(600+r*math.cos(l[n]),325+r*math.sin(l[n])),3)
                    n+=1
                else:
                    break
        for event in pygame.event.get():
            if event.type== QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if anr.collidepoint(event.pos):
                    ani =True
                    cni=False
                    fpi=False
                    sci=False
                elif cnr.collidepoint(event.pos):
                    cni =True
                    ani=False
                    fpi=False
                    sci=False
                elif fpr.collidepoint(event.pos):
                    fpi=True
                    ani=False
                    cni=False
                    sci=False
                elif scr.collidepoint(event.pos):
                    sci=True
                    ani=False
                    cni=False
                    fpi=False
                else:
                    ani=False
                    cni=False
                    fpi=False
                    sci=False

            if event.type == pygame.KEYDOWN and ani:
                if event.key == pygame.K_RETURN:
                    try:
                        an=int(txt)
                        if an>108 or an<0:
                            an=1
                        m=csh(an)
                        l=pc(m,an)
                    except:
                        pass
                    txt = ""
                    ani=False
                elif event.key == pygame.K_BACKSPACE:
                    txt = txt[:-1]
                else:
                    txt += event.unicode
                screen.blit(fo.render(txt,True,(255,255,255)),anr)
            elif event.type == pygame.KEYDOWN and cni:
                if event.key == pygame.K_RETURN:
                    try:
                        charge=int(txt)
                        if abs(charge)>3:
                            charge=3
                        if an-charge<0:
                            charge=0
                        m=csh(an-charge)
                        l=pc(m,an-charge)
                    except:
                        pass
                    txt = ""
                    cni=False
                elif event.key == pygame.K_BACKSPACE:
                    txt = txt[:-1]
                else:
                    txt += event.unicode
                screen.blit(fo.render(txt,True,(255,255,255)),cnr)
            elif event.type == pygame.KEYDOWN and fpi:
                if event.key == pygame.K_RETURN:
                    try:
                        fps=int(txt)
                        if fps<=0:
                            fps=1
                    except:
                        pass
                    txt = ""
                    fpi=False
                elif event.key == pygame.K_BACKSPACE:
                    txt = txt[:-1]
                else:
                    txt += event.unicode
                screen.blit(fo.render(txt,True,(255,255,255)),fpr)
            elif event.type == pygame.KEYDOWN and sci:
                if event.key == pygame.K_RETURN:
                    try:
                        if float(txt)<=0:
                            txt=12
                        scale=10**float(txt)
                    except:
                        pass
                    txt = ""
                    sci=False
                elif event.key == pygame.K_BACKSPACE:
                    txt = txt[:-1]
                else:
                    txt += event.unicode
                screen.blit(fo.render(txt,True,(255,255,255)),scr)

        pygame.draw.rect(screen,(135,206,235),anr,2)
        pygame.draw.rect(screen,(135,206,235),cnr,2)
        pygame.draw.rect(screen,(135,206,235),fpr,2)
        pygame.draw.rect(screen,(135,206,235),scr,2)
        screen.blit(ant,antr)
        screen.blit(cnt,cntr)
        screen.blit(fpt,fptr)
        screen.blit(sct,sctr)
        if not ani:
            screen.blit(fo.render(str(an),True,(255,255,255)),anr)
        if not cni:
            screen.blit(fo.render(str(charge),True,(255,255,255)),cnr)
        if not fpi:
            screen.blit(fo.render(str(fps),True,(255,255,255)),fpr)
        if not sci:
            screen.blit(fo.render(str(math.log10(scale)),True,(255,255,255)),scr)
        pygame.display.update()
        pygame.time.Clock().tick(60)

main(scale)