import unreal
ues=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
les=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
for label,fn in [
 ('ues.get_editor_world',lambda:ues.get_editor_world()),
 ('ues.get_game_world',lambda:ues.get_game_world()),
 ('les.get_world',lambda:les.get_world()),
]:
 try:
  w=fn(); print(label, w.get_name() if w else None, w.get_map_name() if w else '')
 except Exception as e: print(label,'ERR',e)
print('pie instance?', unreal.EditorLevelLibrary.get_selected_level_actors()[:1])
