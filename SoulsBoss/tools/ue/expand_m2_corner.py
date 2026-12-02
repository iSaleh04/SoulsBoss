# -*- coding: utf-8 -*-
"""Close the two open sides of L_M2_BeautySlice into a 30 m x 30 m hall using Medieval Dungeon pieces as shipped.

Idempotent: actors labelled M2X_* are destroyed and rebuilt. Original actors (including Collision_*_M2) are untouched;
new hidden collision blockers cover only the added area. Moonlight enters through the window pieces on the far walls.
"""
import unreal

MAP = '/Game/SoulsBoss/Maps/L_M2_BeautySlice'
ARCH = '/Game/MedievalDungeon/Meshes/Architecture/Dungeon/'
PROPS = '/Game/MedievalDungeon/Meshes/Props/'
SIZE = 3000  # hall extent in cm; original corner was 0..1800
TILE = 600
N = SIZE // TILE

les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
if not world.get_path_name().startswith(MAP + '.'):
    les.load_level(MAP)

for a in eas.get_all_level_actors():
    if a.get_actor_label().startswith('M2X_'):
        eas.destroy_actor(a)

V = lambda x, y, z: unreal.Vector(float(x), float(y), float(z))
R = lambda p, y, r=0.0: unreal.Rotator(pitch=float(p), yaw=float(y), roll=float(r))
count = 0


def mesh(name, label, loc, yaw=0.0, folder=ARCH):
    global count
    a = eas.spawn_actor_from_object(unreal.load_object(None, folder + name), V(*loc), R(0, yaw), False)
    a.set_actor_label('M2X_' + label)
    count += 1
    return a


def bp(path, label, loc, yaw=0.0):
    a = eas.spawn_actor_from_object(unreal.load_object(None, path), V(*loc), R(0, yaw), False)
    a.set_actor_label('M2X_' + label)
    return a


def blocker(label, center, size):
    cube = unreal.load_object(None, '/Engine/BasicShapes/Cube.Cube')
    a = eas.spawn_actor_from_object(cube, V(*center), R(0, 0), False)
    a.set_actor_label('M2X_Collision_' + label)
    a.set_actor_scale3d(V(size[0] / 100.0, size[1] / 100.0, size[2] / 100.0))
    a.set_actor_hidden_in_game(True)
    c = a.static_mesh_component
    c.set_visibility(False, True)
    c.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS)
    c.set_collision_profile_name('BlockAll')


# Floor and vaulted ceiling for every tile outside the original 3x3.
for ix in range(N):
    for iy in range(N):
        if ix < 3 and iy < 3:
            continue
        mesh('SM_Floor', f'Floor_{ix}_{iy}', (ix * TILE, iy * TILE, 0))
        mesh('SM_Ceiling', f'Ceiling_{ix}_{iy}', (ix * TILE + 300, iy * TILE + 300, 500))

# Extend the two original walls to the new length.
for i in range(3, N):
    mesh('SM_Dungeon_Wall', f'Wall_South_{i}', (i * TILE, 0, 0), -90)
    mesh('SM_Dungeon_Wall', f'Wall_West_{i}', (0, i * TILE, 0), 0)

# Far walls (east x=SIZE, north y=SIZE). Alternate solid stone and tall windows so moonlight has an entry.
WINDOWS = {1, 3}
for i in range(N):
    for side, loc, yaw in (('East', (SIZE, i * TILE, 0), 0), ('North', (i * TILE, SIZE, 0), -90)):
        if i in WINDOWS:
            mesh('SM_Small_Window_Half', f'Wall_{side}_{i}_WinLow', loc, yaw)
            mesh('SM_Large_Window_Half', f'Wall_{side}_{i}_WinHigh', (loc[0], loc[1], 200), yaw)
        else:
            mesh('SM_Dungeon_Wall', f'Wall_{side}_{i}', loc, yaw)
# Decorative arch facing on the middle segment of each far wall, offset inward.
mesh('SM_Decorative_Arches', 'Arches_East', (SIZE - 40, 2 * TILE, 0), 180 if False else 0)
mesh('SM_Decorative_Arches', 'Arches_North', (2 * TILE, SIZE - 40, 0), -90)

# Pillars on the new grid lines so the hall reads as a colonnade receding into the dark.
PILLARS = [(2400, 0), (3000, 0), (0, 2400), (0, 3000), (3000, 3000), (3000, 1200), (3000, 1800), (3000, 2400),
           (1200, 3000), (1800, 3000), (2400, 3000), (2400, 2400)]
for x, y in PILLARS:
    mesh('SM_Pillar', f'Pillar_{x}_{y}', (x, y, 0))

# Sparse dressing in the new depth, kept to existing props.
mesh('SM_Stone_Coffin', 'Coffin_North', (2050, 2780, 0), 90, PROPS)
mesh('SM_Dirt_Mound_A', 'Dirt_East', (2650, 1450, 0), 40, PROPS)
mesh('SM_Pot_A_Complete', 'Pot_NE', (2800, 2750, 0), 10, PROPS)

# Collision for the added area only; originals stay as they were.
blocker('Floor_East', (2400, 900, -10), (1200, 1800, 20))
blocker('Floor_North', (1500, 2400, -10), (3000, 1200, 20))
blocker('Wall_South_Ext', (2400, -20, 300), (1200, 40, 600))
blocker('Wall_West_Ext', (-20, 2400, 300), (40, 1200, 600))
blocker('Wall_East', (SIZE + 20, SIZE / 2, 300), (40, SIZE, 600))
blocker('Wall_North', (SIZE / 2, SIZE + 20, 300), (SIZE, 40, 600))
# Pillars, old and new, so the player cannot walk through stone.
for a in eas.get_all_level_actors():
    l = a.get_actor_label()
    if l.startswith('Pillar_') or l.startswith('M2X_Pillar_'):
        p = a.get_actor_location()
        blocker('Pillar_' + l.replace('M2X_', ''), (p.x, p.y, 225), (110, 110, 450))

print('meshes', count)
print('save', les.save_current_level())
