import asyncio
import subprocess
from pathlib import Path
import edge_tts

scripts = {
"kk": ("kk-KZ-DauletNeural", "Цилиндрдің радиусы төрт сантиметр, биіктігі жеті сантиметр. Табан ауданын, бүйір және толық бет аудандарын, көлемін табамыз. Алдымен табан ауданы: пи көбейтілген радиустың квадраты, он алты пи. Бүйір бетінің ауданы: екі пи көбейтілген радиус пен биіктік, елу алты пи. Толық бетінің ауданы: бүйір бетіне екі табан ауданын қосамыз, сексен сегіз пи. Көлемі: табан ауданын биіктікке көбейтеміз, жүз он екі пи."),
"ru": ("ru-RU-DmitryNeural", "Радиус цилиндра четыре сантиметра, высота семь сантиметров. Найдём площади основания, боковой и полной поверхности, а также объём. Площадь основания равна пи умножить на квадрат радиуса: шестнадцать пи. Боковая поверхность: два пи умножить на радиус и высоту, пятьдесят шесть пи. Полная поверхность: прибавим площади двух оснований, получим восемьдесят восемь пи. Объём равен площади основания, умноженной на высоту: сто двенадцать пи."),
"en": ("en-US-GuyNeural", "The cylinder has a radius of four centimeters and a height of seven centimeters. Find its base area, lateral area, total surface area and volume. The base area is pi times the radius squared, sixteen pi. The lateral area is two pi times the radius times the height, fifty-six pi. Add the two bases to get the total surface area, eighty-eight pi. Multiply the base area by the height to get the volume, one hundred twelve pi.")
}
async def main():
    Path("narration").mkdir(exist_ok=True)
    for lang,(voice,script) in scripts.items():
        await edge_tts.Communicate(script,voice,rate="+0%").save(f"narration/cylinder_{lang}.mp3")
if __name__=="__main__":
    asyncio.run(main())
