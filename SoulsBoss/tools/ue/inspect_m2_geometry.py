import unreal
eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
A = '/Game/MedievalDungeon/Meshes/Architecture/Dungeon/'
for n in ['SM_Floor', 'SM_Dungeon_Wall', 'SM_Dungeon_Wall_Decorative_A', 'SM_Pillar', 'SM_Ceiling', 'SM_DoorWay', 'SM_Decorative_Arches',
          'SM_Large_Window_Half', 'SM_Half_Arch', 'SM_Ceiling_Arch_A', 'SM_Wall_Floor_Trim']:
    m = unreal.load_object(None, A + n)
    b = m.get_bounding_box()
    print('MESH', n, [round(v, 1) for v in (b.min.x, b.min.y, b.min.z, b.max.x, b.max.y, b.max.z)])
for a in eas.get_all_level_actors():
    l = a.get_actor_label()
    if l.startswith(('Wall_', 'Pillar', 'Collision', 'Ceiling_0', 'Torch', 'Floor_2', 'PlayerStart')):
        o, e = a.get_actor_bounds(False)
        print('ACT', l, [round(v) for v in (a.get_actor_location().x, a.get_actor_location().y, a.get_actor_location().z)],
              round(a.get_actor_rotation().yaw), 'bmin', [round(o.x - e.x), round(o.y - e.y), round(o.z - e.z)], 'bmax', [round(o.x + e.x), round(o.y + e.y), round(o.z + e.z)])
