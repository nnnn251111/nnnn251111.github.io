"""OpenMontage video-edit recipes: preserve order and playback rate; web-safe silent exports."""
from pathlib import Path
import subprocess,json,concurrent.futures,sys
SRC=Path(sys.argv[1] if len(sys.argv)>1 else '/home/karthus_chen/nt/ys视频');SITE=Path(__file__).resolve().parents[1];ROOT=SITE/'production'
WORK=ROOT/'normalized';WORK.mkdir(exist_ok=True)
QSPI=Path(sys.argv[2] if len(sys.argv)>2 else '/home/karthus_chen/nt/QSpi/outputs/showcase_20261221/v3_complete')
# Only the measured trailing black intervals are trimmed; no task footage is removed.
TRIMS={'2/PI05_RTC_2.mp4':26.866667,'2/PI05_RTC_失败情况1.mp4':11.266667}
JOBS=[
('teleop-single',['1/单臂遥操.mp4'],1280,720),('teleop-dual',['1/双臂遥操.mp4'],1280,720),
('policy-towel',['2/R1ARM叠毛巾.mp4'],960,540),('policy-act',['2/双臂ACTdemo.mp4'],720,1280),('policy-tea',['2/R1ARM倒茶.mp4'],960,540),
('policy-base-success',['2/PI05_base_成功1.mp4','2/PI05_base_成功2.mp4'],720,1280),
('policy-rtc',['2/PI05_RTC_1.mp4','2/PI05_RTC_2.mp4'],720,1280),
('policy-base-failure',['2/PI05_base_失败情况1.mp4','2/PI05_base_失败情况2.mp4'],720,1280),
('policy-rtc-failure',['2/PI05_RTC_失败情况1.mp4'],720,1280),
('qspi-method',['3/QSpi方案.mp4'],1920,1080),('qspi-examples',[f'qspi-showcase/episode_{i}.mp4' for i in ['099','100','114','125','160']],1920,1080),
('lingbot-execution',['4/lingbot_真机部署_1.mp4'],720,1280),
('lingbot-visualization',['4/Lingbot_部署_1.mp4'],1280,720)]
def run(cmd):subprocess.run(cmd,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
def probe(path):return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(path)]))
def make(job):
 key,files,w,h=job;segments=[];boundaries=[];total=0
 for i,name in enumerate(files):
  original=QSPI/name.split('/',1)[1] if name.startswith('qspi-showcase/') else SRC/name;meta=probe(original);v=next(s for s in meta['streams'] if s['codec_type']=='video');dur=min(float(v.get('duration',meta['format']['duration'])),TRIMS.get(name,1e9));out=WORK/f'{key}-{i}.mp4'
  if not out.exists():
   vf=f'scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=0x111b24,setsar=1,fps=30'
   # Short fades at concatenation boundaries, without overlap or omitted source frames.
   if len(files)>1:vf+=f',fade=t=in:st=0:d=0.15,fade=t=out:st={max(0,dur-.15):.6f}:d=0.15'
   run(['ffmpeg','-y','-hide_banner','-loglevel','error','-threads','2','-i',str(original),'-t',f'{dur:.6f}','-vf',vf,'-an','-c:v','libx264','-threads','3','-preset','fast','-crf','24','-pix_fmt','yuv420p','-movflags','+faststart',str(out)])
  length=float(probe(out)['format']['duration']);boundaries.append({'file':name,'start':round(total,3),'duration':round(length,3),'source_duration':float(v.get('duration',meta['format']['duration']))});total+=length;segments.append(out)
 target=SITE/'assets/videos'/f'{key}.mp4'
 listing=WORK/f'{key}.txt';listing.write_text(''.join(f"file '{s.as_posix()}'\n" for s in segments))
 run(['ffmpeg','-y','-hide_banner','-loglevel','error','-f','concat','-safe','0','-i',str(listing),'-an','-c:v','copy','-movflags','+faststart',str(target)])
 poster=SITE/'assets/posters'/f'{key}.jpg'
 run(['ffmpeg','-y','-hide_banner','-loglevel','error','-ss',str(min(total*.25,5)),'-i',str(target),'-vf','scale=960:540:force_original_aspect_ratio=decrease,pad=960:540:(ow-iw)/2:(oh-ih)/2:color=0x111b24','-frames:v','1','-q:v','3',str(poster)])
 data={'key':key,'src':f'assets/videos/{key}.mp4','poster':f'assets/posters/{key}.jpg','duration':round(total,3),'width':w,'height':h,'segments':boundaries,'bytes':target.stat().st_size}
 print(f'DONE {key}: {total:.2f}s {target.stat().st_size/1e6:.2f}MB',flush=True);return data
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:results=list(pool.map(make,JOBS))
 (ROOT/'edit_manifest.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print('ALL MEDIA DONE',flush=True)
