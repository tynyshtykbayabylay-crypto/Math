from manim import *
import os
config.pixel_width=1080
config.pixel_height=1920
config.frame_width=8
config.frame_height=128/9
config.frame_rate=30
config.background_color="#101C35"
class Demo(Scene):
    def construct(self):
        title=Text("MathVideoStudio",font_size=48).to_edge(UP)
        eq=MathTex(r"(x+2)^2=25",font_size=70)
        self.play(Write(title),Write(eq))
        self.wait(2)
        for s in [r"x+2=\pm5",r"x=-2\pm5",r"x\in\{-7,3\}"]:
            nxt=MathTex(s,font_size=70)
            self.play(TransformMatchingTex(eq,nxt))
            eq=nxt
            self.wait(3)
        self.wait(2)
