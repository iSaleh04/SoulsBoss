import unreal
les=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True, True)
ok=les.load_level('/Game/MedievalDungeon/Maps/Demonstration')
print('load_level result',ok)
ues=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
world=ues.get_editor_world()
print('world',world.get_name() if world else None)
if world:
    actors=unreal.GameplayStatics.get_all_actors_of_class(world,unreal.Actor.static_class())
    print('actors',len(actors))
    print('first',[a.get_actor_label() for a in actors[:15]])
