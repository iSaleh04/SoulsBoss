import unreal
les=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
world=les.get_world()
print('world',world.get_name() if world else None)
print('map',world.get_map_name() if world else None)
print('current_level',les.get_current_level())
