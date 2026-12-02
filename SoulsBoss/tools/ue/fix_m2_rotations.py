import unreal
les=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
eas=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

def r(p=0.0,y=0.0,ro=0.0): return unreal.Rotator(pitch=float(p),yaw=float(y),roll=float(ro))

def yaw_for(label):
    if label.startswith('Wall_South'): return -90
    if label in ('Boss_Pedestal','Boss_Statue'): return -135
    if label=='Stone_Coffin_West': return 15
    if label=='Stone_Coffin_Lid': return 25
    if label=='Wall_Chains_South': return -90
    if label=='Pot_C': return 20
    if label=='Gargoyle_West': return 135
    if label=='Old_Table': return -35
    if label in ('Torch_Main_West','Torch_Statue_West'): return 90
    if label in ('Torch_Main_South','Torch_Statue_South'): return 180
    if label=='Main_Candle_Holder': return -25
    if label.startswith('PlayerStart'): return 45
    return 0
count=0
for a in eas.get_all_level_actors():
    label=a.get_actor_label()
    y=yaw_for(label)
    if label=='Boss_Sword_Relic':
        a.set_actor_rotation(r(0,-20,88),False); count+=1
    elif y or label.startswith(('Wall_West','Floor_','Ceiling_','Pillar_','Dirt_','Pot_A')):
        a.set_actor_rotation(r(0,y,0),False); count+=1
print('corrected rotations',count)
print('save',les.save_current_level())
