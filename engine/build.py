"""Fabrique un épisode complet.
  python3 engine/build.py episodes/epXX tts            # voix
  python3 engine/build.py episodes/epXX plan           # affiche le minutage
  python3 engine/build.py episodes/epXX frames [t ...] # planche contact de contrôle -> episodes/epXX/check.jpg
  python3 engine/build.py episodes/epXX video          # rendu des plans (2 en parallèle) + son + assemblage -> out/
"""
import sys, os, subprocess, json, glob
ENG = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ENG)
epdir = os.path.abspath(sys.argv[1]); cmd = sys.argv[2]
ROOT = os.path.dirname(os.path.dirname(epdir))
if cmd == 'tts':
    subprocess.run([sys.executable, os.path.join(ENG, 'tts.py'), epdir] + sys.argv[3:], check=True); sys.exit()
import core
EP = core.load_episode(epdir); TL = EP.TL
fmt = lambda x: f"{int(x // 60)}:{x % 60:05.2f}"
if cmd == 'plan':
    for n, s, e in TL.SHOT_TIMES: print(f"{n:10s} {fmt(s)} -> {fmt(e)} ({e - s:.1f}s)")
    print('TOTAL', fmt(TL.TOTAL))
elif cmd == 'frames':
    from PIL import Image, ImageDraw
    ts = [float(x) for x in sys.argv[3:]] or [s + (e - s) * 0.6 for (n, s, e) in TL.SHOT_TIMES]
    tw, th = 360, 640; cols = 5; rows = (len(ts) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * tw, rows * (th + 28)), 'white'); d = ImageDraw.Draw(sheet)
    for k, t in enumerate(ts):
        p = f'/tmp/f_{k}.png'; core.frame(t).write_to_png(p)
        x, y = (k % cols) * tw, (k // cols) * (th + 28)
        sheet.paste(Image.open(p).convert('RGB').resize((tw, th)), (x, y + 28)); d.text((x + 6, y + 6), fmt(t), fill='black')
    out = os.path.join(epdir, 'check.jpg'); sheet.save(out, quality=85); print(out)
elif cmd == 'video':
    seg = os.path.join(epdir, 'segs'); os.makedirs(seg, exist_ok=True)
    jobs = []
    for k, (n, s, e) in enumerate(TL.SHOT_TIMES):
        f0, f1 = round(s * core.FPS), round(e * core.FPS)
        if k == len(TL.SHOT_TIMES) - 1: f1 = round(TL.TOTAL * core.FPS)
        out = os.path.join(seg, f'{k:02d}_{n}.mp4')
        if not os.path.exists(out): jobs.append([sys.executable, os.path.join(ENG, 'core.py'), 'seg', epdir, str(f0), str(f1), out])
    running = []
    while jobs or running:
        while jobs and len(running) < 2: running.append(subprocess.Popen(jobs.pop(0)))
        for p in running[:]:
            if p.poll() is not None:
                running.remove(p)
                if p.returncode: sys.exit('rendu échoué')
        import time; time.sleep(1)
    import importlib.util, audio_lib
    spec = importlib.util.spec_from_file_location('music', os.path.join(epdir, 'music.py')); MU = importlib.util.module_from_spec(spec); spec.loader.exec_module(MU)
    A = audio_lib.Mixer(EP); MU.cues(A)
    raw = os.path.join(epdir, 'mix_raw.wav'); A.write(raw)
    mix = os.path.join(epdir, 'mix.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11', '-ar', '48000', mix], check=True)
    segs = sorted(f for f in glob.glob(os.path.join(seg, '*.mp4')) if '.part' not in f)
    lst = os.path.join(epdir, 'concat.txt'); open(lst, 'w').write(''.join(f"file '{f}'\n" for f in segs))
    vid = os.path.join(epdir, 'video_only.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', vid], check=True)
    os.makedirs(os.path.join(ROOT, 'out'), exist_ok=True)
    final = os.path.join(ROOT, 'out', f'La Bible racontée - Épisode {EP.NUM}.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', mix, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', final + '.part.mp4'], check=True)
    os.replace(final + '.part.mp4', final)
    print(final, subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', final]).decode().strip())
