"""Verify observed cells from inputs and unobserved cells from the parent record."""
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np


def sounds(path):
    with wave.open(str(path), 'rb') as f:
        assert (f.getframerate(), f.getsampwidth(), f.getnchannels()) == (48000, 2, 2)
        audio = np.frombuffer(f.readframes(f.getnframes()), '<i2').reshape(-1, 48000, 2)
    assert len(audio) in (3, 5, 12, 25, 51)
    assert not audio[:, :18432].any() and not audio[:, 23808:].any()
    signal = audio.mean(2)[:, 19200:21120]
    energy = abs(np.fft.rfft(signal * np.hanning(1920)**0.4, 4800))**2
    assert (energy.sum(1) > 0).all()
    return np.rint(energy @ (10*np.arange(2401)) / energy.sum(1)).astype(int).tolist()


def video(path, n):
    info = json.loads(subprocess.check_output([
        'ffprobe', '-v', 'error', '-show_streams', '-of', 'json', str(path)]))['streams']
    assert len(info) == 1 and info[0]['codec_type'] == 'video'
    stream = info[0]
    fps, size = 30, 720
    assert stream['codec_name'] == 'h264' and int(stream['nb_frames']) == fps*n
    assert stream['height'] == size and stream['width'] == (720 if n == 12 else 2000)
    assert float(stream['duration']) == n and float(stream['start_time']) == 0
    vf = f'select=eq(mod(n\\,{fps})\\,{int(.4*fps)}),'
    if n != 12:
        # Only the right-hand diagram defines simulated positions.
        vf += 'crop=720:720:1280:0,'
        size = 800
    vf += f'scale={size//2}:{size//2}'
    buf = subprocess.check_output([
        'ffmpeg', '-v', 'error', '-threads', '2', '-i', str(path), '-vf', vf,
        '-fps_mode', 'passthrough', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'])
    images = np.frombuffer(buf, 'u1').reshape(n, size//2, size//2, 3).astype('int16')
    pos = []
    for i, frame in enumerate(images):
        if n == 12:
            if i % 6 < 2:
                pos.append(None)
                continue
            # Locate the grey hammer against the yellow table above the contact point.
            band = frame[90:145, 42:318]
            metal = (abs(band[:, :, 0]-band[:, :, 2]) < 32) & (band.mean(2) > 67)
            xx = np.where(metal.mean(0) > 0.55)[0]
            assert len(xx) > 8
            center = 2 * (float(np.median(xx)) + 42)
            assert abs(center - size/2) >= 15
            pos.append('L' if center < size/2 else 'R')
        elif i < 2:
            pos.append(None)
        else:
            cells = [(r+1, c+1) for r in range(7) for c in range(7)
                     if (frame[(137+86*r)//2, (120+86*c)//2, 1:] > [155,145]).all()]
            assert len(cells) == 1
            pos.append(list(cells[0]))
    return pos


def observed(assets):
    freq=sounds(assets/'input.wav')
    pos=video(assets/'input.mp4',len(freq))
    return {tuple(p):int(abs(f-freq[0])<abs(f-freq[1])) for f,p in zip(freq[2:],pos[2:])}


if __name__=='__main__':
    root=Path(__file__).resolve().parents[2]
    assets=Path(sys.argv[1]) if len(sys.argv)>1 else root/'environment/assets'
    measured=observed(assets)
    # The input only determines measured labels. Check remaining cells against
    # the withheld full-scan records available solely to the verifier.
    ref=json.loads((root/'tests/evidence/observations.json').read_text(encoding='utf8'))
    truth=json.loads((root/'tests/gt.json').read_text(encoding='utf8'))['answer']
    hidden={tuple(e['position']):int(e['inside']) for e in ref['withheld']}
    assert not measured.keys() & hidden.keys()
    full=measured | hidden
    assert len(full)==49 and len(measured)==len(ref['events'])-2
    assert all(full[r+1,c+1]==int(truth[r][c]) for r in range(7) for c in range(7))
    print(json.dumps(dict(observed_verified=len(measured),withheld_from_parent=len(hidden),total=49)))
