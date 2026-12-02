import unreal
print('PPV attrs',[x for x in dir(unreal.PostProcessVolume) if 'setting' in x.lower() or 'unbound' in x.lower() or 'priority' in x.lower()])
print('PPS attrs exposure',[x for x in dir(unreal.PostProcessSettings) if any(t in x.lower() for t in ['exposure','metering','bloom','contrast','gamma','vignette'])])
print('PPS attrs color',[x for x in dir(unreal.PostProcessSettings) if any(t in x.lower() for t in ['contrast','saturation','white','temperature'])])
