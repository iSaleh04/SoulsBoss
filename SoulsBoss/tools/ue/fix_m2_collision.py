import unreal
les=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
eas=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
# Medieval Dungeon's decorative modular meshes ship without collision primitives.
# Add hidden engine-cube collision blockers inside this project-owned level only.
cube=unreal.load_object(None,'/Engine/BasicShapes/Cube.Cube')
existing=None
for a in eas.get_all_level_actors():
    if a.get_actor_label()=='Collision_Floor_M2': existing=a
if not existing and cube:
    a=eas.spawn_actor_from_object(cube,unreal.Vector(900,900,-10),unreal.Rotator(0,0,0),False)
else:
    a=existing
if a:
    try: a.set_actor_label('Collision_Floor_M2')
    except Exception: pass
    # Basic cube is 100cm per side. 18x18 tiles x/y, 20cm thick in z.
    a.set_actor_scale3d(unreal.Vector(18.0,18.0,0.2))
    a.set_actor_hidden_in_game(True)
    try:
        c=a.static_mesh_component
        c.set_visibility(False,True)
        c.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS)
        c.set_collision_profile_name('BlockAll')
    except Exception as e: print('collision setup err',e)
    print('floor collision ready')
# Simple wall blockers at the two solid corner boundaries.
for label,loc,scale in [
    ('Collision_Wall_South_M2',(900,-20,300),(18.0,0.4,6.0)),
    ('Collision_Wall_West_M2',(-20,900,300),(0.4,18.0,6.0)),
]:
    found=None
    for x in eas.get_all_level_actors():
        if x.get_actor_label()==label: found=x
    b=found or (eas.spawn_actor_from_object(cube,unreal.Vector(*loc),unreal.Rotator(0,0,0),False) if cube else None)
    if b:
        try: b.set_actor_label(label)
        except Exception: pass
        b.set_actor_location(unreal.Vector(*loc),False,False)
        b.set_actor_scale3d(unreal.Vector(*scale))
        b.set_actor_hidden_in_game(True)
        try:
            c=b.static_mesh_component
            c.set_visibility(False,True)
            c.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS)
            c.set_collision_profile_name('BlockAll')
        except Exception as e: print('wall collision err',e)
        print('wall collision ready',label)
print('save',les.save_current_level())
