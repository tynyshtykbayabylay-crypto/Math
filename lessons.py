from manim import *
import os
config.pixel_width=1080
config.pixel_height=1920
config.frame_width=8
config.frame_height=128/9
config.frame_rate=30
config.background_color="#101C35"
LANG=os.getenv("VIDEO_LANG","en")
WORDS={"en":["Cylinder","Find the surface area and volume","Answer","Solve the inequality"],"ru":["Цилиндр","Найдите площадь и объём","Ответ","Решите неравенство"],"kk":["Цилиндр","Ауданын және көлемін табыңыз","Жауабы","Теңсіздікті шешіңіз"]}[LANG]
def line(s,y,color=WHITE):
    m=MathTex(s,font_size=52,color=color)
    if m.width>7: m.scale_to_fit_width(7)
    return m.move_to([0,y,0])
class CylinderLesson(Scene):
    def construct(self):
        self.play(Write(Text(WORDS[0],font_size=52).to_edge(UP)))
        top=Ellipse(width=3,height=.8,color=BLUE).move_to(UP*3.8)
        bottom=top.copy().shift(DOWN*2.5)
        sides=VGroup(*[Line(top.get_center()+RIGHT*x,bottom.get_center()+RIGHT*x,color=BLUE) for x in [-1.5,1.5]])
        self.play(Create(top),Create(bottom),Create(sides))
        self.play(Write(line(r"r=4,\quad h=7",.6)))
        for i,s in enumerate([r"S_0=\pi\cdot4^2=16\pi",r"S_b=2\pi\cdot4\cdot7=56\pi",r"S=56\pi+32\pi=88\pi",r"V=16\pi\cdot7=112\pi"]):
            self.play(Write(line(s,-.7-i*1.3,YELLOW if i==3 else WHITE)),run_time=2)
            self.wait(4)
        self.wait(3)
class RadicalLesson(Scene):
    def construct(self):
        self.play(Write(Text(WORDS[3],font_size=44).to_edge(UP)))
        for i,s in enumerate([r"(x+1)\sqrt{9-x^2}\geq0",r"9-x^2\geq0",r"-3\leq x\leq3",r"x=\pm3\ \Rightarrow\ 0\geq0",r"-3<x<3:\quad x+1\geq0",r"x\geq-1",r"x\in\{-3\}\cup[-1,3]"]):
            self.play(Write(line(s,4.7-i*1.5,YELLOW if i==6 else WHITE)),run_time=2)
            self.wait(3)
        self.wait(3)
