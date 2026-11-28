from manim import *
import os
config.pixel_width=1080
config.pixel_height=1920
config.frame_width=8
config.frame_height=128/9
config.frame_rate=30
config.background_color="#FFFFFF"
NAVY="#142D58"
GOLD="#B88719"
AZURE="#568FC7"
EMERALD="#16805D"
LANG=os.getenv("VIDEO_LANG","en")
W={
"kk":["Цилиндр","Радиусы 4 см, биіктігі 7 см.","Табан, бүйір және толық бет","аудандарын, көлемін табыңыз.","Табан ауданы","Бүйір бет ауданы","Толық бет ауданы","Көлем","Жауабы","Теңсіздікті шешіңіз","Мүмкін мәндер жиыны","Шеткі нүктелер","Аралықта түбір оң","Шешімдер жиыны"],
"ru":["Цилиндр","Радиус 4 см, высота 7 см.","Найдите площади основания, боковой","и полной поверхности, объём.","Площадь основания","Боковая поверхность","Полная поверхность","Объём","Ответ","Решите неравенство","Область допустимых значений","Граничные точки","Внутри интервала корень положителен","Множество решений"],
"en":["Cylinder","Radius 4 cm, height 7 cm.","Find the base, lateral and total","surface areas and the volume.","Base area","Lateral surface area","Total surface area","Volume","Answer","Solve the inequality","Domain","Endpoints","Inside the interval the root is positive","Solution set"]}[LANG]
def txt(s,y,size=36,color=NAVY):
    m=Text(s,font_size=size,color=color,font="DejaVu Sans")
    if m.width>7.2:m.scale_to_fit_width(7.2)
    return m.move_to(UP*y)
def eq(s,y,color=NAVY):
    m=MathTex(s,font_size=48,color=color)
    if m.width>7.2:m.scale_to_fit_width(7.2)
    return m.move_to(UP*y)
class CylinderLesson(Scene):
    def construct(self):
        self.play(Write(txt(W[0],6.2,54)))
        prompt=VGroup(*[txt(W[i],5.2-(i-1)*.65) for i in range(1,4)])
        self.play(Write(prompt),run_time=2)
        self.wait(4)
        top=Ellipse(width=3.4,height=.9,color=AZURE).move_to(UP*2.8)
        bottom=top.copy().shift(DOWN*3)
        sides=VGroup(*[Line(top.get_center()+RIGHT*x,bottom.get_center()+RIGHT*x,color=AZURE) for x in [-1.7,1.7]])
        body=Polygon(top.get_left(),top.get_right(),bottom.get_right(),bottom.get_left(),stroke_width=0,fill_color=AZURE,fill_opacity=.25)
        rad=Line(top.get_center(),top.get_right(),color=GOLD)
        ht=Line(top.get_right(),bottom.get_right(),color=EMERALD)
        rl=MathTex("r=4",font_size=34,color=GOLD).next_to(rad,UP,buff=.12)
        hl=MathTex("h=7",font_size=34,color=EMERALD).next_to(ht,RIGHT,buff=.15)
        shade=VGroup(*[Line(top.get_center()+RIGHT*x,bottom.get_center()+RIGHT*x,stroke_width=4,color=interpolate_color(ManimColor("#173B70"),ManimColor("#C5E5FF"),1-abs(x)/1.7)) for x in np.linspace(-1.65,1.65,65)])
        self.play(FadeIn(shade),Create(top),Create(bottom),Create(sides),Create(rad),Create(ht),Write(rl),Write(hl))
        self.wait(2)
        steps=[
        (W[4],r"S_0=\pi r^2",r"S_0=\pi\cdot4^2=16\pi"),
        (W[5],r"S_b=2\pi rh",r"S_b=2\pi\cdot4\cdot7=56\pi"),
        (W[6],r"S=S_b+2S_0",r"S=56\pi+32\pi=88\pi"),
        (W[7],r"V=S_0h",r"V=16\pi\cdot7=112\pi")]
        previous=None
        for i,(label,formula,calc) in enumerate(steps):
            if previous:self.play(FadeOut(previous))
            self.play(top.animate.set_fill(GOLD if i==0 else AZURE,opacity=.5 if i in [0,2,3] else 0),bottom.animate.set_fill(AZURE,opacity=.5 if i in [2,3] else 0),rad.animate.set_color(GOLD),ht.animate.set_color(EMERALD),run_time=.6)
            if i==1:self.play(FadeIn(body),Indicate(rad),Indicate(ht))
            elif i==2:self.play(Indicate(top),Indicate(bottom),Indicate(sides))
            elif i==3:self.play(body.animate.set_fill(EMERALD,opacity=.5),Indicate(ht))
            else:self.play(Indicate(rad))
            title=txt(label,-1.5,40)
            a=eq(formula,-2.5)
            b=eq(calc,-3.5,GOLD)
            self.play(Write(title),Write(a),run_time=1.6)
            self.play(Write(b),run_time=1.8)
            self.wait(3)
            previous=VGroup(title,a,b)
        self.play(FadeOut(previous))
        ans=VGroup(txt(W[8],-1.3,42,GOLD),eq(r"S_0=16\pi,\quad S_b=56\pi",-2.3),eq(r"S=88\pi,\quad V=112\pi",-3.3))
        self.play(Write(ans),run_time=2)
        self.wait(4)
class RadicalLesson(Scene):
    def construct(self):
        self.play(Write(txt(W[9],6.2,48)),Write(eq(r"(x+1)\sqrt{9-x^2}\geq0",5.1)))
        self.wait(3)
        self.play(Write(txt(W[10],4.1)),Write(eq(r"9-x^2\geq0\ \Rightarrow\ -3\leq x\leq3",3.2)))
        axis=NumberLine(x_range=[-4,4,1],length=6.4,include_numbers=True,font_size=26,color=NAVY).move_to(DOWN*3.7)
        domain=Line(axis.n2p(-3),axis.n2p(3),color=AZURE,stroke_width=9)
        self.play(Create(axis),Create(domain))
        self.wait(2)
        self.play(Write(txt(W[11],2.2)),Write(eq(r"x=\pm3\ \Rightarrow\ 0\geq0",1.4)))
        dots=VGroup(*[Dot(axis.n2p(x),color=GOLD) for x in [-3,3]])
        self.play(FadeIn(dots))
        self.wait(3)
        self.play(Write(txt(W[12],.4,30)),Write(eq(r"-3<x<3:\quad x+1\geq0",-0.5)),Write(eq(r"x\geq-1",-1.3)))
        self.wait(3)
        segment=Line(axis.n2p(-1),axis.n2p(3),color=EMERALD,stroke_width=10)
        self.play(FadeOut(domain),Create(segment),FadeIn(Dot(axis.n2p(-1),color=EMERALD)),dots[1].animate.set_color(EMERALD))
        self.play(Write(txt(W[13],-5,36)),Write(eq(r"x\in\{-3\}\cup[-1,3]",-6,GOLD)))
        self.wait(5)
