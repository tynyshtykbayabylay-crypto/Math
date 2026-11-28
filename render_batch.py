import argparse
import os
import subprocess
from pathlib import Path

def run(*args, **kwargs):
    subprocess.run(args, check=True, **kwargs)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--languages", nargs="+", choices=["kk","ru","en"], default=["kk","ru","en"])
    p.add_argument("--music", type=Path, help="Optional soundtrack you have permission to use")
    a = p.parse_args()
    if a.music and not a.music.is_file():
        p.error("Music file not found")
    output = Path("output")
    output.mkdir(exist_ok=True)
    for lang in a.languages:
        env = dict(os.environ, VIDEO_LANG=lang)
        for scene in ["CylinderLesson","RadicalLesson"]:
            media = Path("media") / lang / scene
            run("manim","--disable_caching","-qh","-r","1080,1920","--media_dir",str(media),"lessons.py",scene,env=env)
            source = next(media.rglob(scene+".mp4"))
            target = output / (scene+"_"+lang+".mp4")
            cmd = ["ffmpeg","-y","-i",str(source)]
            if a.music:
                cmd += ["-stream_loop","-1","-i",str(a.music),"-map","0:v:0","-map","1:a:0","-af","volume=0.12","-c:a","aac","-shortest"]
            cmd += ["-c:v","libx264","-pix_fmt","yuv420p","-movflags","+faststart",str(target)]
            run(*cmd)
            run("ffprobe","-v","error","-show_entries","stream=width,height,codec_name:format=duration",str(target))
if __name__ == "__main__":
    main()
