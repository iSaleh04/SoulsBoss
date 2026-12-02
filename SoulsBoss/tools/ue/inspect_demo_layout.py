import unreal
ues=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
world=ues.get_editor_world()
actors=unreal.GameplayStatics.get_all_actors_of_class(world,unreal.StaticMeshActor.static_class())
for pat in ['SM_Floor','SM_Dungeon_Wall','SM_Crypt_Wall','SM_Crypt_Floor','SM_Torch','BP_Torch','SM_Pillar','SM_Half_Arch']:
 rows=[]
 for a in actors:
  try:
   smc=a.static_mesh_component
   sm=smc.static_mesh if smc else None
   name=sm.get_name() if sm else ''
   if pat in name or pat in a.get_actor_label():
    loc=a.get_actor_location(); rot=a.get_actor_rotation()
    rows.append((a.get_actor_label(),name,(round(loc.x,1),round(loc.y,1),round(loc.z,1)),(round(rot.pitch,1),round(rot.yaw,1),round(rot.roll,1))))
  except Exception: pass
 print('\n',pat,len(rows))
 for r in rows[:30]: print(r)
