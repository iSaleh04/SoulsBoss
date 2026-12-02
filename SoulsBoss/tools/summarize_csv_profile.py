import csv, glob, os, statistics
csv.field_size_limit(1 << 30)
d = os.path.expandvars(r'%LOCALAPPDATA%\UnrealEngine\5.8\Saved\Profiling\CSV')
f = max(glob.glob(os.path.join(d, '*.csv')), key=os.path.getmtime)
rows = list(csv.reader(open(f, encoding='utf-8', errors='replace')))
h = rows[0]
data = [r for r in rows[1:] if len(r) >= len(h) - 1 and r[h.index('FrameTime')].replace('.', '', 1).isdigit()]
meta = [r for r in rows[1:] if r and r[0].startswith('[HasHeaderRowAtEnd]') or (r and '[' in r[0] and 'resx' in ''.join(r).lower())]
print(os.path.basename(f), len(data), 'frames')
cols = [c for c in h if c in ('FrameTime', 'GameThreadTime', 'RenderThreadTime', 'GPUTime', 'RHIThreadTime', 'MemoryFreeMB', 'PhysicalUsedMB')
        or c.startswith('GPUMem/') or c in ('RHI/DrawCalls', 'RHI/PrimitivesDrawn') or c.startswith('View/')]
tail = data[-750:]
for c in cols:
    i = h.index(c)
    v = sorted(float(r[i]) for r in tail if r[i] not in ('', None))
    if v:
        print('%-30s mean %8.2f  p50 %8.2f  p95 %8.2f  max %8.2f' % (c, statistics.mean(v), v[len(v)//2], v[int(len(v)*.95)], v[-1]))
i = h.index('FrameTime'); v = [float(r[i]) for r in tail]
print('last %d frames: FPS mean %.1f, FPS at p95 frame time %.1f' % (len(v), 1000/statistics.mean(v), 1000/sorted(v)[int(len(v)*.95)]))
for r in rows[-3:]:
    s = ','.join(r)
    for key in ('resx', 'resy', 'ScreenPercentage', 'rhi'):
        j = s.lower().find(key.lower())
        if j >= 0: print('meta', s[j:j+40])
