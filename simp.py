import pygame,math
from pygame.locals import*
from pygame import mixer
mixer.init()
pygame.init()

screen= pygame.display.set_mode((1200,600),pygame.RESIZABLE)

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
ort=fo.render('SandBox>',True,(255,255,255))
ortr=ort.get_rect()
ortr.center=((1100,550))
cle=fo.render('Clear',True,(1,50,32))
cler=cle.get_rect()
cler.center=((1050,25))
bck=fo.render('<Back',True,(1,50,32))
bckr=bck.get_rect()
bckr.center=((150,25))
xl=fo.render('X:',True,(50,205,50))
xlr=xl.get_rect()
xlr.center=((1028,38))
yl=fo.render('Y:',True,(50,205,50))
ylr=yl.get_rect()
ylr.center=((1028,78))
vx=fo.render('Vx:',True,(50,205,50))
vxr=vx.get_rect()
vxr.center=((1028,118))
vy=fo.render('Vy:',True,(50,205,50))
vyr=vy.get_rect()
vyr.center=((1028,158))
sub=fo.render('Submit:',True,(50,205,50))
subr=sub.get_rect()
subr.center=((1080,198))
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
    scale = 10**(13)
    anr=pygame.Rect(1050,30,75,20)
    cnr=pygame.Rect(1050,70,75,20)
    fpr=pygame.Rect(1050,110,75,20)
    scr=pygame.Rect(1050,150,75,20)
    orr=pygame.Rect(1025,542,145,20)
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
                elif orr.collidepoint(event.pos):
                    orp()
                else:
                    ani=False
                    cni=False
                    fpi=False
                    sci=False

            if ani:
                if event.type == pygame.KEYDOWN:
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
            elif cni:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        try:
                            charge=int(txt)
                            if abs(charge)>3 or an-charge<0 or an==0:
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
            elif fpi:
                if event.type == pygame.KEYDOWN:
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
            elif sci:
                if event.type == pygame.KEYDOWN:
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
        pygame.draw.rect(screen,(150,100,150),orr)
        screen.blit(ant,antr)
        screen.blit(cnt,cntr)
        screen.blit(fpt,fptr)
        screen.blit(sct,sctr)
        screen.blit(ort,ortr)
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

def orp():
    pannel=pygame.Rect(0,0,1200,50)
    apr=pygame.Rect(375,15,20,20)
    aer=pygame.Rect(775,15,20,20)
    simr=pygame.Rect(585,10,30,30)
    clr=pygame.Rect(1000,15,100,20)
    bkr=pygame.Rect(100,15,100,20)
    depr=pygame.Rect(900,15,20,20)
    xlrr=pygame.Rect(1050,30,75,20)
    ylrr=pygame.Rect(1050,70,75,20)
    vxrr=pygame.Rect(1050,110,75,20)
    vyrr=pygame.Rect(1050,150,75,20)
    subrr=pygame.Rect(1050,190,75,20)
    swrr=pygame.Rect(1025,190,20,20)
    scale=10**(-10)
    scf=10**(-12)
    mp=1.673*(10**(-27))
    me=mp
    pl=[]
    el=[]
    pv=[]
    ev=[]
    ap=False
    ae=False
    sim=False
    dep=False
    xla=False
    yla=False
    vxa=False
    vya=False
    ta=True
    x=600
    y=325
    Vx=0
    Vy=0
    fps=60
    txt=""
    while True:
        screen.fill((0,0,0))
        for event in pygame.event.get():
            if event.type== QUIT:
                pygame.quit()
                exit()
            if event.type==MOUSEBUTTONDOWN:
                if event.pos[1]<50:
                    if apr.collidepoint(event.pos):
                        ap=True
                        ae=False
                    elif aer.collidepoint(event.pos):
                        ae=True
                        ap=False
                    elif simr.collidepoint(event.pos):
                        sim=not sim
                    elif clr.collidepoint(event.pos) and dep==False:
                        pl=[]
                        el=[]
                        pv=[]
                        ev=[]
                        ap=False
                        ae=False
                    elif bkr.collidepoint(event.pos):
                        main()
                    elif depr.collidepoint(event.pos):
                        dep=not dep
                    else:
                        ap=False
                        ae=False
                else: 
                    if ap==True and [event.pos[0],event.pos[1]] not in pl and [event.pos[0],event.pos[1]] not in el:
                        pl.append([event.pos[0],event.pos[1]])
                        pv.append([0,0])
                    elif ae==True and [event.pos[0],event.pos[1]] not in el and [event.pos[0],event.pos[1]] not in pl:
                        el.append([event.pos[0],event.pos[1]])
                        ev.append([0,0])
                if dep==True:
                    if xlrr.collidepoint(event.pos):
                        xla=True
                        print("xla")
                        yla=False
                        vxa=False
                        vya=False
                    elif ylrr.collidepoint(event.pos):
                        print("yla")
                        yla=True
                        xla=False
                        vxa=False
                        vya=False
                    elif vxrr.collidepoint(event.pos):
                        print("vx")
                        vxa=True
                        xla=False
                        yla=False
                        vya=False
                    elif vyrr.collidepoint(event.pos):
                        print("vy")
                        vya=True
                        xla=False
                        yla=False
                        vxa=False
                    elif swrr.collidepoint(event.pos):
                        ta=not ta
                    elif subrr.collidepoint(event.pos):
                        print("sub")
                        if ta:
                            if [x,y] not in pl and [x,y] not in el:
                                pl.append([x,y])
                                pv.append([Vx,Vy])
                        else:
                            if [x,y] not in pl and [x,y] not in el:
                                el.append([x,y])
                                ev.append([Vx,Vy])
                        dep=False
                    else:
                        xla=False
                        yla=False
                        vxa=False
                        vya=False
            if dep==True:
                if xla:
                    print("x1")
                    if event.type == pygame.KEYDOWN:
                        print("xi")
                        if event.key == pygame.K_RETURN:
                            print("x:"+txt)
                            try:
                                if x>=0 or x<=1200:
                                    x=int(txt)
                            except:
                                pass
                            txt = ""
                            xla=False
                        elif event.key == pygame.K_BACKSPACE:
                            txt = txt[:-1]
                        else:
                            txt += event.unicode
                    screen.blit(fo.render(txt,True,(255,255,255)),xlrr)
                elif yla:
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_RETURN:
                            print("y"+txt)
                            try:
                                if y>=50 or y<=600:
                                    y=int(txt)
                            except:
                                pass
                            txt = ""
                            yla=False
                        elif event.key == pygame.K_BACKSPACE:
                            txt = txt[:-1]
                        else:
                            txt += event.unicode
                    screen.blit(fo.render(txt,True,(255,255,255)),ylrr)
                elif vxa:
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_RETURN:
                            print("vx"+txt)
                            try:
                                Vx=int(txt)
                            except:
                                pass
                            txt = ""
                            vxa=False
                        elif event.key == pygame.K_BACKSPACE:
                            txt = txt[:-1]
                        else:
                            txt += event.unicode
                    screen.blit(fo.render(txt,True,(255,255,255)),vxrr)
                elif vya:
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_RETURN:
                            print("vy"+txt)
                            try:
                                Vy=int(txt)
                            except:
                                pass
                            txt = ""
                            vya=False
                        elif event.key == pygame.K_BACKSPACE:
                            txt = txt[:-1]
                        else:
                            txt += event.unicode
                    screen.blit(fo.render(txt,True,(255,255,255)),vyrr)
        pygame.draw.rect(screen,(128,128,128),pannel)
        if ap==True:
            pygame.draw.circle(screen,(100,100,100),(385,25),12)
        if ae==True:
            pygame.draw.circle(screen,(100,100,100),(785,25),12)
        pygame.draw.rect(screen,(255,255,255),clr)
        pygame.draw.rect(screen,(150,100,150),bkr)
        pygame.draw.circle(screen,(255,0,0),(385,25),10)
        pygame.draw.circle(screen,(0,0,255),(785,25),10)
        pygame.draw.circle(screen,(0,0,0),(910,25),10)
        pygame.draw.line(screen,(100,200,25),(910,15),(910,35),3)
        pygame.draw.line(screen,(100,200,25),(900,25),(920,25),3)
        screen.blit(cle,cler)
        screen.blit(bck,bckr)
        if dep==True:
            pygame.draw.rect(screen,(0,0,0),[990,28,200,200])
            pygame.draw.rect(screen,(255,255,255),[990,28,200,200],2)
            pygame.draw.rect(screen,(135,206,235),xlrr,2)
            pygame.draw.rect(screen,(135,206,235),ylrr,2)
            pygame.draw.rect(screen,(135,206,235),vxrr,2)
            pygame.draw.rect(screen,(135,206,235),vyrr,2)
            pygame.draw.rect(screen,(150,100,150),subrr)
            if ta==False:
                pygame.draw.rect(screen,(255,0,0),swrr)
            if ta ==True:
                pygame.draw.rect(screen,(0,0,255),swrr)
            screen.blit(xl,xlr)
            screen.blit(yl,ylr)
            screen.blit(vx,vxr)
            screen.blit(vy,vyr)
            screen.blit(sub,subr)
            if not xla:
                screen.blit(fo.render(str(x),True,(255,255,255)),xlrr)
            if not yla:
                screen.blit(fo.render(str(y),True,(255,255,255)),ylrr)
            if not vxa:
                screen.blit(fo.render(str(Vx),True,(255,255,255)),vxrr)
            if not vya:
                screen.blit(fo.render(str(Vy),True,(255,255,255)),vyrr)
        if sim==True:
            pygame.draw.circle(screen,(100,100,100),(598,25),17)
            for i in range(len(pl)):
                for j in range(len(el)):
                    r=((pl[i][0]-el[j][0])**2+(pl[i][1]-el[j][1])**2)**(1/2)
                    f=9*(10**9)*((1.6*(10**(-19)))/(r*scale))**2
                    pv[i][0]+=f/mp*(el[j][0]-pl[i][0])*scf/fps/r
                    pv[i][1]+=f/mp*(el[j][1]-pl[i][1])*scf/fps/r
                    ev[j][0]+=f/me*(pl[i][0]-el[j][0])*scf/fps/r
                    ev[j][1]+=f/me*(pl[i][1]-el[j][1])*scf/fps/r
            for i in range(len(pl)-1):
                for j in range(i+1,len(pl)):
                    r2=((pl[i][0]-pl[j][0])**2+(pl[i][1]-pl[j][1])**2)**(1/2)
                    f=9*(10**9)*((1.6*(10**(-19)))/(r2*scale))**2
                    pv[i][0]-=f/mp*(pl[j][0]-pl[i][0])*scf/fps/r2
                    pv[i][1]-=f/mp*(pl[j][0]-pl[i][1])*scf/fps/r2
                    pv[j][0]-=f/mp*(pl[i][0]-pl[j][0])*scf/fps/r2
                    pv[j][1]-=f/mp*(pl[i][1]-pl[j][1])*scf/fps/r2
            for i in range(len(el)-1):
                for j in range(i+1,len(el)):
                    r2=((el[i][0]-el[j][0])**2+(el[i][1]-el[j][1])**2)**(1/2)
                    f=9*(10**9)*((1.6*(10**(-19)))/(r2*scale))**2
                    ev[i][0]-=f/me*(el[j][0]-el[i][0])*scf/fps/r2
                    ev[i][1]-=f/me*(el[j][1]-el[i][1])*scf/fps/r2
                    ev[j][0]-=f/me*(el[i][0]-el[j][0])*scf/fps/r2
                    ev[j][1]-=f/me*(el[i][1]-el[j][1])*scf/fps/r2
            for i in range(len(pl)):
                if pl[i][0]+pv[i][0]/fps<1200 and pl[i][0]+pv[i][0]/fps>0:
                    pl[i][0]+=pv[i][0]/fps
                else:
                    pv[i][0]=0
                if pl[i][1]+pv[i][1]/fps<600 and pl[i][1]+pv[i][1]/fps>50:
                    pl[i][1]+=pv[i][1]/fps
                else:
                    pv[i][1]=0
            for i in range(len(el)):
                if el[i][0]+ev[i][0]/fps<1200 and el[i][0]+ev[i][0]/fps>0:
                    el[i][0]+=ev[i][0]/fps
                else:
                    ev[i][0]=0
                if el[i][1]+ev[i][1]/fps<600 and el[i][1]+ev[i][1]/fps>50:
                    el[i][1]+=ev[i][1]/fps
                else:
                    ev[i][1]=0
        pygame.draw.polygon(screen,(0,255,255),[(590,15),(610,25),(590,35)])
        for i in pl:
            pygame.draw.circle(screen,(255,0,0),i,8)
        for i in el:
            pygame.draw.circle(screen,(0,0,255),i,5)
        pygame.display.update()
        pygame.time.Clock().tick(fps)
        
main()