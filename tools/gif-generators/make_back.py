src=open('make_arms.py',encoding='utf8').read()
exec(src[:src.index('def curl(title,close):')])
def cablecurl(p,label):
    im,d=mkimg();hip,sh=stand(d,0)
    a=4;E=pt(sh,44,a);fa=L(6,150,p);Hh=pt(E,42,fa)
    # low pulley tower in front
    rect(d,cx+118,150,cx+138,404,MC,4);rect(d,cx+96,396,cx+160,408,MC,4);disc(d,(cx+108,392),9)
    d.line([ (cx+108)*SS,392*SS,Hh[0]*SS,Hh[1]*SS],fill=(210,214,222,255),width=3*SS)
    capsule(d,sh,E,17,12,SK2);capsule(d,E,Hh,12,10,SK2);disc(d,Hh,11)
    ov,o=newov(im);bi=L(.35,1,p)
    mid=((sh[0]+E[0])/2+7,(sh[1]+E[1])/2);el(o,mid[0],mid[1],7,19,bi,rot=-a)
    fm=((E[0]+Hh[0])/2,(E[1]+Hh[1])/2);el(o,fm[0],fm[1],6,15,L(.2,.7,p),rot=-fa+180)
    return finish(im,ov,"Cable Curl (side view)",label,[("Biceps",bi),("Forearms",L(.2,.7,p))])
run("cable-curl",cablecurl,0,1,"Low cable, elbows at your sides","Squeeze the biceps at the top","1. Curl the handle up, elbows stay still","2. Lower slowly, arms almost straight")
