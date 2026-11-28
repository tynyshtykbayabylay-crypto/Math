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
class CylinderLesson(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=65*DEGREES,theta=-45*DEGREES)
        title=txt(W[0],6.2,54)
        prompt=VGroup(*[txt(W[i],5.2-(i-1)*.65) for i in range(1,4)])
        self.add_fixed_in_frame_mobjects(title,prompt)
        self.play(Write(title),Write(prompt))
        self.wait(4)
        # Keep the model in the upper half of the projected frame.
        shift=self.camera.rotation_matrix.T @ np.array([0,1.6,0]) if hasattr(self.camera,"rotation_matrix") else np.array([0,0,1.6])
        model=Cylinder(radius=1.35,height=2.36,direction=OUT,show_ends=False,resolution=(24,48),fill_color=AZURE,fill_opacity=.72,stroke_width=.15)
        top=Surface(lambda u,v: np.array([u*np.cos(v),u*np.sin(v),1.18]),u_range=[0,1.35],v_range=[0,TAU],resolution=(8,48),fill_color=AZURE,fill_opacity=.9,stroke_width=0)
        bottom=top.copy().shift(IN*2.36)
        radius=Line3D(start=[0,0,1.19],end=[1.35,0,1.19],color=GOLD,thickness=.035)
        height=Line3D(start=[1.55,0,-1.18],end=[1.55,0,1.18],color=EMERALD,thickness=.035)
        solid=VGroup(model,top,bottom,radius,height).shift(shift)
        self.play(FadeIn(solid))
        labels=eq(r"r=4\,\mathrm{cm},\quad h=7\,\mathrm{cm}",-.65)
        self.add_fixed_in_frame_mobjects(labels)
        self.play(Write(labels))
        self.play(Rotate(solid,angle=TAU,axis=OUT,about_point=shift),run_time=4,rate_func=linear)
        steps=[(W[4],r"S_0=\pi r^2",r"S_0=\pi\cdot4^2=16\pi"),(W[5],r"S_b=2\pi rh",r"S_b=2\pi\cdot4\cdot7=56\pi"),(W[6],r"S=S_b+2S_0",r"S=56\pi+32\pi=88\pi"),(W[7],r"V=S_0h",r"V=16\pi\cdot7=112\pi")]
        previous=None
        for i,(label,formula,calc) in enumerate(steps):
            if previous is not None:self.play(FadeOut(previous))
            self.play(top.animate.set_fill(GOLD if i in [0,2] else AZURE,opacity=.9),bottom.animate.set_fill(GOLD if i==2 else AZURE,opacity=.9),model.animate.set_fill(GOLD if i in [1,2] else EMERALD if i==3 else AZURE,opacity=.8),run_time=.8)
            a=txt(label,-1.7,40)
            b=eq(formula,-2.8)
            d=eq(calc,-3.9,GOLD)
            previous=VGroup(a,b,d)
            self.add_fixed_in_frame_mobjects(a,b,d)
            self.play(Write(a),Write(b),run_time=1.6)
            self.play(Write(d),Rotate(solid,angle=PI/2,axis=OUT,about_point=shift),run_time=2)
            self.wait(3)
        self.play(FadeOut(previous))
        ans=VGroup(txt(W[8],-1.7,42,GOLD),eq(r"S_0=16\pi,\quad S_b=56\pi",-2.8),eq(r"S=88\pi,\quad V=112\pi",-3.9))
        self.add_fixed_in_frame_mobjects(ans)
        self.play(Write(ans))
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
