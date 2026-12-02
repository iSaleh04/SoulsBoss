import unreal
les=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
eas=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()

# Match the lighting model already proven by the Medieval Dungeon demo in UE5.8.
for a in eas.get_all_level_actors():
    label=a.get_actor_label()
    if label.startswith('Torch_'):
        for c in a.get_components_by_class(unreal.PointLightComponent.static_class()):
            c.set_editor_property('intensity',5000.0)
            c.set_editor_property('attenuation_radius',1000.0)
            c.set_editor_property('volumetric_scattering_intensity',4.0)
        print('restored demo torch settings',label)
    elif label=='Dim_Cool_SkyLight':
        c=a.get_component_by_class(unreal.SkyLightComponent.static_class())
        c.set_editor_property('intensity',0.5)
        c.set_editor_property('cast_shadows',True)
        print('matched demo skylight')
    elif label=='Interior_Low_Fog':
        c=a.get_component_by_class(unreal.ExponentialHeightFogComponent.static_class())
        c.set_editor_property('fog_density',0.02)
        c.set_editor_property('enable_volumetric_fog',True)
        print('matched demo fog')

pps=unreal.GameplayStatics.get_all_actors_of_class(world,unreal.PostProcessVolume.static_class())
pp=pps[0] if pps else eas.spawn_actor_from_class(unreal.PostProcessVolume.static_class(),unreal.Vector(900,900,0),unreal.Rotator(0,0,0),False)
try: pp.set_actor_label('M2_Demo_Matched_PostProcess')
except Exception: pass
pp.set_editor_property('unbound',True)
pp.set_editor_property('priority',0.0)
s=pp.settings
values={
 'auto_exposure_method':unreal.AutoExposureMethod.AEM_HISTOGRAM,
 'auto_exposure_bias':0.0,
 'auto_exposure_min_brightness':4.000000953674316,
 'auto_exposure_max_brightness':3.1428580284118652,
 'bloom_intensity':0.675000011920929,
 'bloom_threshold':-1.0,
 'vignette_intensity':0.6000000238418579,
}
for k,v in values.items():
    try: setattr(s,k,v)
    except Exception as e: print('attr err',k,e)
    try: setattr(s,'override_'+k,True)
    except Exception as e: print('override err',k,e)
pp.set_editor_property('settings',s)
print('postprocess matched demo')
print('save',les.save_current_level())
