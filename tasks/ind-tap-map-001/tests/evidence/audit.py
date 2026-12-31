"""Reconstruct a response from the two input files, without consulting the annotations."""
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
    assert len(audio) in (12, 51)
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
    if n == 51:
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


def reconstruct(freq, pos):
    assert len(freq) == len(pos)
    if len(freq) == 12:
        answer = ''
        for i in (0, 6):
            ref, first, second = np.array(freq[i:i+6]).reshape(3, 2).mean(1)
            assert ''.join(pos[i+2:i+6]) in ('LLRR', 'RRLL')
            assert abs(first-second) > 800 and abs(abs(first-ref)-abs(second-ref)) > 600
            answer += pos[i+2 if abs(first-ref) < abs(second-ref) else i+4]
        return answer
    assert len(freq) == 51 and len({tuple(p) for p in pos[2:]}) == 49
    grid = [['?']*7 for _ in range(7)]
    for f, (r, c) in zip(freq[2:], pos[2:]):
        assert 1 <= r <= 7 and 1 <= c <= 7
        grid[r-1][c-1] = '1' if abs(f-freq[0]) < abs(f-freq[1]) else '0'
    return [''.join(row) for row in grid]


if __name__ == '__main__':
    assets = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]/'environment/assets'
    freq = sounds(assets/'input.wav')
    print(json.dumps({'answer': reconstruct(freq, video(assets/'input.mp4', len(freq)))}))
