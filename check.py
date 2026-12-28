"""Refuses a video that must not be published: wrong size, length, silent, frozen or too large for GitHub."""
import sys,subprocess,json,re,os
f=sys.argv[1]; j=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',f]))
v=next(s for s in j['streams'] if s['codec_type']=='video'); assert any(s['codec_type']=='audio' for s in j['streams']),'no audio'
assert (v['width'],v['height'],v['r_frame_rate'])==(1080,1920,'30/1'),'wrong format'
assert 28<=float(j['format']['duration'])<=50,'wrong length'; assert os.path.getsize(f)<95e6,'over 95 MB'
e=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-vf','freezedetect=n=-60dB:d=1,blackdetect=d=0.6','-af','volumedetect,silencedetect=n=-45dB:d=1','-f','null','-'],capture_output=True,text=True).stderr
assert not re.search('freeze_start|black_start|silence_start',e),'frozen, black or silent stretch'
assert float(re.search(r'mean_volume: (-?[\d.]+)',e)[1])>-24,'too quiet'; print('CHECK OK')
