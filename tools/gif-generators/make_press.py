src=open('make_shoulder.py',encoding='utf8').read()
exec(src[:src.index('def lateral(p,label):')])
def seated(d):
    rect(d,cx-44,170,cx+44,312,MC,8)          # backrest
    rect(d,cx-62,304,cx+62,318,MC,6);rect(d,cx-8,318,cx+8,FL,MC,3)
    for s in (-1,1):
        hip=(cx+s*22,306);knee=(cx+s*34,340);ank=(cx+s*34,FL-8)
        capsule(d,hip,knee,26,19,SK);capsule(d,knee,ank,19,13,SK)
        d.ellipse([(ank[0]-15)*SS,(ank[1]-4)*SS,(ank[0]+15)*SS,(ank[1]+10)*SS],fill=SK)
    d.polygon([S(z) for z in [(cx-52,192),(cx+52,192),(cx+32,306),(cx-32,306)]],fill=SK)
    capsule(d,(cx,190),(cx,174),16,14,SK)
    d.ellipse([(cx-17)*SS,(148-17)*SS,(cx+17)*SS,(148+17)*SS],fill=SK)
def db(d,c):
    d.rounded_rectangle([(c[0]-17)*SS,(c[1]-6)*SS,(c[0]+17)*SS,(c[1]+6)*SS],radius=4*SS,fill=WH,outline=RIM,width=2*SS)
    for dx in (-15,15): d.rounded_rectangle([(c[0]+dx-5)*SS,(c[1]-12)*SS,(c[0]+dx+5)*SS,(c[1]+12)*SS],radius=3*SS,fill=WH,outline=RIM,width=2*SS)
def press(p,label):
    im,d=mkimg();seated(d)
    ua=L(72,160,p);fa=L(180,172,p)
    pts=[]
    for s in (-1,1):
        sh=(cx+s*52,200)
        E=ang(sh,s*ua,36);H=ang(E,s*fa,31)
        capsule(d,sh,E,17,12,SK2);capsule(d,E,H,12,10,SK2);db(d,H)
        pts.append((sh,E))
    ov,o=newov(im);dl=L(.35,1,p);tr=L(.1,.8,p)
    for sh,E in pts:
        el(o,sh[0],sh[1]+2,15,14,dl)
        el(o,(sh[0]+E[0])/2,(sh[1]+E[1])/2,8,16,tr,rot=0)
    return finish(im,ov,"Dumbbell Shoulder Press (front view)",label,[("Shoulders",dl),("Triceps",tr)])
run("db-shoulder-press",press,0,1,"Elbows out, dumbbells at shoulder height","Arms up. Elbows not locked","1. Press the dumbbells up over the head","2. Lower slowly to shoulder height")
