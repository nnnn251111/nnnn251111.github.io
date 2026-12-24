#!/usr/bin/env python3
"""Validate shipped videos, including full decoding and progressive-MP4 layout."""
from pathlib import Path
import subprocess,json,concurrent.futures
ROOT=Path(__file__).resolve().parents[1]
def check(path):
    meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(path)]))
    stream=next(s for s in meta['streams'] if s['codec_type']=='video')
    assert stream['codec_name']=='h264' and stream['pix_fmt']=='yuv420p',path
    assert not any(s['codec_type']=='audio' for s in meta['streams']),path
    data=path.read_bytes();assert data.index(b'moov')<data.index(b'mdat'),path
    assert len(data)<50_000_000,path
    result=subprocess.run(['ffmpeg','-v','error','-threads','2','-i',str(path),'-an','-f','null','-'],capture_output=True)
    assert result.returncode==0 and not result.stderr,(path,result.stderr.decode())
    return {'file':str(path.relative_to(ROOT)),'duration':float(meta['format']['duration']),'width':stream['width'],'height':stream['height'],'bytes':len(data)}
if __name__=='__main__':
    paths=sorted((ROOT/'assets/videos').glob('*.mp4'))
    assert len(paths)==14,len(paths)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:report=list(pool.map(check,paths))
    hero=next(r for r in report if r['file'].endswith('hero-loop.mp4'))
    assert abs(hero['duration']-32)<.04,hero
    print(json.dumps({'ok':True,'videos':len(report),'total_bytes':sum(r['bytes'] for r in report),'files':report},indent=2))
