import unreal
les=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
eas=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors=eas.get_all_level_actors()

def setlocrot(actor,loc,yaw):
    actor.set_actor_location(unreal.Vector(*loc),False,False)
    actor.set_actor_rotation(unreal.Rotator(0,yaw,0),False)

for a in actors:
    label=a.get_actor_label()
    if label.startswith('PlayerStart'):
        setlocrot(a,(700,700,100),45)
        print('moved playerstart')
    elif label=='Key_Statue_Warm_Light':
        try:
            comp=a.get_component_by_class(unreal.PointLightComponent.static_class())
            comp.set_editor_property('intensity',650.0)
            comp.set_editor_property('attenuation_radius',700.0)
            comp.set_editor_property('volumetric_scattering_intensity',0.7)
            print('dimmed key')
        except Exception as e: print('key err',e)

# Add an unbound post process volume for darker high-contrast exposure.
if not unreal.GameplayStatics.get_all_actors_of_class(unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(),unreal.PostProcessVolume.static_class()):
    pp=eas.spawn_actor_from_class(unreal.PostProcessVolume.static_class(),unreal.Vector(900,900,0),unreal.Rotator(0,0,0),False)
else:
    pp=unreal.GameplayStatics.get_all_actors_of_class(unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(),unreal.PostProcessVolume.static_class())[0]
if pp:
    try: pp.set_actor_label('M2_Dark_Exposure_PostProcess')
    except Exception: pass
    pp.set_editor_property('unbound',True)
    pp.set_editor_property('priority',10.0)
    s=pp.settings
    # Negative exposure offset is the simplest reliable global darkening control.
    for attr,val in [
        ('exposure_offset',-1.8),('b_override_exposure_offset',True),
        ('auto_exposure_bias',-1.2),('override_auto_exposure_bias',True),
        ('auto_exposure_min_brightness',0.35),('override_auto_exposure_min_brightness',True),
        ('auto_exposure_max_brightness',0.8),('override_auto_exposure_max_brightness',True),
        ('bloom_intensity',0.25),('override_bloom_intensity',True),
        ('vignette_intensity',0.35),('override_vignette_intensity',True),
    ]:
        try: setattr(s,attr,val)
        except Exception as e: print('settings attr err',attr,e)
    try: pp.set_editor_property('settings',s)
    except Exception as e: print('settings write err',e)
    print('postprocess configured')
print('save',les.save_current_level())
