import unreal
les=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
eas=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()

# Physically tame the torch lights instead of crushing the whole frame with exposure.
for a in eas.get_all_level_actors():
    label=a.get_actor_label()
    if label.startswith('Torch_'):
        for c in a.get_components_by_class(unreal.PointLightComponent.static_class()):
            c.set_editor_property('intensity',850.0)
            c.set_editor_property('attenuation_radius',520.0)
            c.set_editor_property('volumetric_scattering_intensity',0.65)
        print('tamed',label)

# Remove the experimental post-process volume; it made the frame black and was too coarse.
pps=unreal.GameplayStatics.get_all_actors_of_class(world,unreal.PostProcessVolume.static_class())
for pp in pps:
    print('destroy pp',pp.get_actor_label())
    eas.destroy_actor(pp)
print('save',les.save_current_level())
