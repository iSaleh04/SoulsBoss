import unreal
ues=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
print([x for x in dir(ues) if 'play' in x.lower() or 'pie' in x.lower() or 'world' in x.lower()])
