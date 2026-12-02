import unreal
world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
actors=unreal.GameplayStatics.get_all_actors_of_class(world,unreal.Actor.static_class())
for pat in ['SM_Ceiling','BP_Torch','SM_Torch','BP_Candle','PointLight','SkyLight','ExponentialHeightFog','PostProcess','SM_Statue_Hooded','SM_Chandelier','SM_Fire_Pit']:
 rows=[]
 for a in actors:
  label=a.get_actor_label(); cls=a.get_class().get_name()
  target=''
  try:
   if hasattr(a,'static_mesh_component') and a.static_mesh_component and a.static_mesh_component.static_mesh: target=a.static_mesh_component.static_mesh.get_name()
  except Exception: pass
  if pat.lower() in label.lower() or pat.lower() in cls.lower() or pat.lower() in target.lower():
   loc=a.get_actor_location(); rot=a.get_actor_rotation()
   rows.append((label,cls,target,(round(loc.x,1),round(loc.y,1),round(loc.z,1)),(round(rot.pitch,1),round(rot.yaw,1),round(rot.roll,1))))
 print('\n',pat,len(rows))
 for r in rows[:25]: print(r)
