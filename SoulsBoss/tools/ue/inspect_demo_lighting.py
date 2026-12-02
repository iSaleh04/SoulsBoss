import unreal, collections
les=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
eas=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
import sys
MAP='/Game/MedievalDungeon/Maps/Demonstration'
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
if w.get_path_name().split('.')[0]!=MAP:
    print('load',les.load_level(MAP))
acts=eas.get_all_level_actors()
cnt=collections.Counter(a.get_class().get_name() for a in acts)
print('classes',dict(cnt.most_common(25)))
lc=[unreal.PointLightComponent,unreal.SpotLightComponent,unreal.RectLightComponent,unreal.DirectionalLightComponent,unreal.SkyLightComponent]
agg=collections.Counter()
n=0
for a in acts:
    for cls in lc:
        for c in a.get_components_by_class(cls.static_class()):
            col=c.get_editor_property('light_color')
            key=(cls.__name__,a.get_class().get_name())
            agg[key]+=1
            if n<70 and not (col.r>200 and col.g>150 and col.g<190 and col.b<110):
                extra=''
                try: extra+=' rad=%.0f'%c.get_editor_property('attenuation_radius')
                except Exception: pass
                try: extra+=' units=%s'%c.get_editor_property('intensity_units')
                except Exception: pass
                try: extra+=' vis=%s'%c.get_editor_property('visible')
                except Exception: pass
                loc=c.get_world_location()
                print('%s | %s | %s | I=%.2f col=(%d,%d,%d)%s sh=%s vs=%.2f ind=%.2f loc=(%.0f,%.0f,%.0f) rot=%s'%(a.get_actor_label(),a.get_class().get_name(),cls.__name__,c.get_editor_property('intensity'),col.r,col.g,col.b,extra,c.get_editor_property('cast_shadows'),c.get_editor_property('volumetric_scattering_intensity'),c.get_editor_property('indirect_lighting_intensity'),loc.x,loc.y,loc.z,c.get_world_rotation() if cls in (unreal.SpotLightComponent,unreal.DirectionalLightComponent,unreal.RectLightComponent) else ''))
                n+=1
print('agg',dict(agg))
for a in acts:
    if isinstance(a,unreal.PostProcessVolume):
        s=a.settings
        print('PP',a.get_actor_label(),'unbound',a.get_editor_property('unbound'))
        for k in ['auto_exposure_method','auto_exposure_bias','auto_exposure_min_brightness','auto_exposure_max_brightness','auto_exposure_apply_physical_camera_exposure','bloom_intensity','bloom_threshold','vignette_intensity','color_saturation','color_contrast','color_gamma','scene_color_tint','white_temp','film_toe','film_shoulder','ambient_occlusion_intensity','lumen_scene_lighting_quality','lumen_final_gather_quality','lumen_skylight_leaking','indirect_lighting_intensity','local_exposure_shadow_contrast_scale','local_exposure_highlight_contrast_scale']:
            try:
                ov=getattr(s,'override_'+k,None)
                print('  ',k,getattr(s,k),'ov',ov)
            except Exception as e: print('  ',k,'ERR')
    if isinstance(a,unreal.ExponentialHeightFog):
        c=a.component
        print('FOG',a.get_actor_label(),'dens',c.get_editor_property('fog_density'),'falloff',c.get_editor_property('fog_height_falloff'),'inscat',c.get_editor_property('fog_inscattering_luminance'),'vol',c.get_editor_property('enable_volumetric_fog'),'albedo',c.get_editor_property('volumetric_fog_albedo'),'ext',c.get_editor_property('volumetric_fog_extinction_scale'), 'z', a.get_actor_location().z)
    if isinstance(a,unreal.SkyLight):
        c=a.light_component
        print('SKY',a.get_actor_label(),'src',c.get_editor_property('source_type'),'cube',c.get_editor_property('cubemap'),'lowerblack',c.get_editor_property('lower_hemisphere_is_black'),'real',c.get_editor_property('real_time_capture'))
