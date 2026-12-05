import unreal

MAP_PATH = '/Game/SoulsBoss/Maps/L_M2_BeautySlice'
LABEL = 'M3_TrainingDummy'
SPAWN_LOCATION = unreal.Vector(1000.0, 900.0, 140.0)
SPAWN_ROTATION = unreal.Rotator(pitch=0.0, yaw=-145.0, roll=0.0)

les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

print('loading map', MAP_PATH, les.load_level(MAP_PATH))
actor_class = unreal.load_class(None, '/Script/SoulsBoss.SBTrainingDummy')
print('dummy class', actor_class)
if not actor_class:
    raise SystemExit('SBTrainingDummy class not found')

existing = None
for actor in eas.get_all_level_actors():
    try:
        if actor.get_actor_label() == LABEL:
            existing = actor
            break
    except Exception:
        pass

if existing:
    dummy = existing
    dummy.set_actor_location(SPAWN_LOCATION, False, False)
    dummy.set_actor_rotation(SPAWN_ROTATION, False)
    print('updated existing dummy')
else:
    dummy = eas.spawn_actor_from_class(actor_class, SPAWN_LOCATION, SPAWN_ROTATION, False)
    print('spawned dummy', dummy)

if not dummy:
    raise SystemExit('failed to spawn dummy')
try:
    dummy.set_actor_label(LABEL)
except Exception as exc:
    print('label failed', exc)

print('dummy location', dummy.get_actor_location())
print('save', les.save_current_level())
