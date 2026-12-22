import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
S = sys.argv[1]; O = sys.argv[2] if len(sys.argv) > 2 else S + '/deliverables/SFDN_08_YouTube_FullEpisode_v1.mp4'
d = [float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',S+'/yt/build/co%d.mp4'%i],capture_output=True,text=True).stdout) for i in range(8)]
m = WhisperModel('large-v3', device='cpu', compute_type='int8'); t = 0
for i, n in enumerate(d):
    a = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-t',str(n),'-i',O,'-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout, np.float32)
    seg, _ = m.transcribe(a, language='en', beam_size=5, word_timestamps=True, condition_on_previous_text=False)
    w = [x for s in seg for x in s.words]
    print('%d  %5.2f-%5.2f  %s   [first %.2f last end %.2f of %.2f]' % (i+1, t, t+n, ''.join(x.word for x in w).strip(), w[0].start if w else -1, w[-1].end if w else -1, n), flush=True); t += n
