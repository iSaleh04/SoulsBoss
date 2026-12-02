import unreal

MAP_PATH='/Game/SoulsBoss/Maps/L_M2_BeautySlice'
ARCH='/Game/MedievalDungeon/Meshes/Architecture/Dungeon'
PROPS='/Game/MedievalDungeon/Meshes/Props'
TA='/Game/TA_Sample_Statue/Models'

eal=unreal.EditorAssetLibrary
les=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
eas=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

for d in ['/Game/SoulsBoss','/Game/SoulsBoss/Maps']:
    if not eal.does_directory_exist(d):
        print('make directory',d,eal.make_directory(d))

if eal.does_asset_exist(MAP_PATH):
    print('map exists; loading for rebuild is not supported, aborting',MAP_PATH)
    raise SystemExit(1)

print('creating map',MAP_PATH,les.new_level(MAP_PATH,False))

def vec(x,y,z): return unreal.Vector(float(x),float(y),float(z))
def rot(p,y,r=0.0): return unreal.Rotator(pitch=float(p),yaw=float(y),roll=float(r))

def label(actor,name):
    try: actor.set_actor_label(name)
    except Exception: pass
    return actor

def spawn_mesh(path,name,location,yaw=0.0,pitch=0.0,roll=0.0,scale=1.0):
    obj=unreal.load_object(None,path)
    if not obj:
        print('MISSING MESH',path); return None
    a=eas.spawn_actor_from_object(obj,vec(*location),rot(pitch,yaw,roll),False)
    if a:
        label(a,name)
        if scale!=1.0:
            a.set_actor_scale3d(vec(scale,scale,scale))
    return a

def spawn_bp(path,name,location,yaw=0.0,pitch=0.0,roll=0.0):
    obj=unreal.load_object(None,path)
    if not obj:
        print('MISSING BP',path); return None
    a=eas.spawn_actor_from_object(obj,vec(*location),rot(pitch,yaw,roll),False)
    if a: label(a,name)
    return a

# Floor: 3 x 3 modular 600 cm tiles. Pivots are lower corner in local XY.
for ix in range(3):
    for iy in range(3):
        spawn_mesh(ARCH+'/SM_Floor',f'Floor_{ix}_{iy}',(ix*600,iy*600,0),0)

# Corner walls. Wall meshes extend +Y 600 cm and rise 600 cm.
# South wall runs +X by rotating -90.
for i in range(3):
    spawn_mesh(ARCH+'/SM_Dungeon_Wall',f'Wall_South_{i}',(i*600,0,0),-90)
# West wall runs +Y with default orientation.
for i in range(3):
    spawn_mesh(ARCH+'/SM_Dungeon_Wall',f'Wall_West_{i}',(0,i*600,0),0)

# Decorative inner wall faces in the corner, reusing original wall variants unmodified.
spawn_mesh(ARCH+'/SM_Dungeon_Wall_Decorative_A','Wall_South_Decorative',(600,4,0),-90)
spawn_mesh(ARCH+'/SM_Dungeon_Wall_Decorative_D','Wall_West_Decorative',(4,600,0),0)

# Pillars frame the corner and the open/dark edges.
for name,loc,yaw in [
    ('Pillar_Corner',(0,0,0),0),
    ('Pillar_South_End',(1800,0,0),0),
    ('Pillar_West_End',(0,1800,0),0),
    ('Pillar_Open_Darkness',(1800,1800,0),0),
    ('Pillar_Mid_South',(900,120,0),0),
    ('Pillar_Mid_West',(120,900,0),0),
]:
    spawn_mesh(ARCH+'/SM_Pillar',name,loc,yaw)

# Vaulted ceiling modules; pivots are centered.
for ix in range(3):
    for iy in range(3):
        spawn_mesh(ARCH+'/SM_Ceiling',f'Ceiling_{ix}_{iy}',(ix*600+300,iy*600+300,500),0)

# Central statue focal point near the corner but far enough for camera movement.
spawn_mesh(TA+'/SM_TA_Sample_Pedestal_01','Boss_Pedestal',(1120,1120,0),-135)
spawn_mesh(TA+'/SM_TA_Sample_Statue_01','Boss_Statue',(1120,1120,45),-135)
# Sword placed as a separate relic leaning/standing near the pedestal.
spawn_mesh(TA+'/SM_TA_Sample_Sword_01','Boss_Sword_Relic',(1038,1185,45),-20,0,88)

# Crypt/dungeon props to sell scale and silhouette, kept sparse.
spawn_mesh(PROPS+'/SM_Stone_Coffin','Stone_Coffin_West',(260,1200,0),15)
spawn_mesh(PROPS+'/SM_Stone_Coffin_Lid','Stone_Coffin_Lid',(350,1265,0),25)
spawn_mesh(PROPS+'/SM_Decor_Chains_A','Wall_Chains_South',(820,20,245),-90)
spawn_mesh(PROPS+'/SM_Decor_Chains_B','Wall_Chains_West',(20,760,255),0)
spawn_mesh(PROPS+'/SM_Dirt_Mound_A','Dirt_Mound_A',(1470,420,0),0)
spawn_mesh(PROPS+'/SM_Dirt_Mound_C','Dirt_Mound_C',(420,1510,0),0)
spawn_mesh(PROPS+'/SM_Pot_A_Complete','Pot_A',(260,260,0),0)
spawn_mesh(PROPS+'/SM_Pot_C_Complete','Pot_C',(330,250,0),20)
spawn_mesh(PROPS+'/SM_Gargoyle_Statue_On_Stand','Gargoyle_West',(150,1640,0),135)
spawn_mesh(PROPS+'/SM_Table','Old_Table',(1520,1500,0),-35)

# Torches: few, warm, readable. Blueprint includes original flame/light behavior.
torch_bp='/Game/MedievalDungeon/Blueprints/BP_Torch.BP_Torch'
spawn_bp(torch_bp,'Torch_Main_West',(55,760,205),90)
spawn_bp(torch_bp,'Torch_Main_South',(760,55,205),180)
spawn_bp(torch_bp,'Torch_Statue_West',(80,1450,205),90)
spawn_bp(torch_bp,'Torch_Statue_South',(1450,80,205),180)

# A candle holder near the statue acts as the single dominant practical light cluster.
spawn_bp('/Game/MedievalDungeon/Blueprints/BP_Candle_Holder.BP_Candle_Holder','Main_Candle_Holder',(930,930,0),-25)

# Supplemental dim point light for statue silhouette; torches/candles remain the visible sources.
def set_color_linear(component,r,g,b):
    try:
        component.set_light_color(unreal.LinearColor(r,g,b,1.0))
        return
    except Exception:
        pass
    try:
        component.set_light_color(unreal.Color(int(r*255),int(g*255),int(b*255),255))
    except Exception as e:
        print('color set failed',e)

pl=eas.spawn_actor_from_class(unreal.PointLight.static_class(),vec(1040,1040,250),rot(0,0),False)
if pl:
    label(pl,'Key_Statue_Warm_Light')
    try:
        comp=pl.get_component_by_class(unreal.PointLightComponent.static_class())
        comp.set_editor_property('intensity',1800.0)
        comp.set_editor_property('attenuation_radius',850.0)
        comp.set_editor_property('cast_shadows',True)
        comp.set_editor_property('mobility',unreal.ComponentMobility.MOVABLE)
        set_color_linear(comp,1.0,0.20,0.045)
        comp.set_editor_property('volumetric_scattering_intensity',1.6)
    except Exception as e: print('point light setup error',e)

# Very dim cool sky fill so silhouettes do not become pure black.
sky=eas.spawn_actor_from_class(unreal.SkyLight.static_class(),vec(900,900,450),rot(0,0),False)
if sky:
    label(sky,'Dim_Cool_SkyLight')
    try:
        comp=sky.get_component_by_class(unreal.SkyLightComponent.static_class())
        comp.set_editor_property('intensity',0.12)
        comp.set_editor_property('mobility',unreal.ComponentMobility.MOVABLE)
        comp.set_editor_property('cast_shadows',False)
        comp.set_editor_property('lower_hemisphere_color',unreal.LinearColor(0.005,0.008,0.015,1.0))
    except Exception as e: print('skylight setup error',e)

# Fog: sparse interior haze, volumetric but restrained for the 4GB GPU target.
fog=eas.spawn_actor_from_class(unreal.ExponentialHeightFog.static_class(),vec(900,900,0),rot(0,0),False)
if fog:
    label(fog,'Interior_Low_Fog')
    try:
        comp=fog.get_component_by_class(unreal.ExponentialHeightFogComponent.static_class())
        comp.set_editor_property('fog_density',0.018)
        comp.set_editor_property('enable_volumetric_fog',True)
        comp.set_editor_property('volumetric_fog_scattering_distribution',0.35)
        comp.set_editor_property('volumetric_fog_start_distance',250.0)
        comp.set_editor_property('volumetric_fog_distance',5000.0)
    except Exception as e: print('fog setup error',e)

# Player start faces the statue/corner diagonal.
ps=eas.spawn_actor_from_class(unreal.PlayerStart.static_class(),vec(430,430,100),rot(0,45),False)
if ps: label(ps,'PlayerStart_M2')

# Move the editor camera close to the intended gameplay view for immediate review.
les.set_level_viewport_camera_info(vec(430,430,170),rot(-12,45,0))
print('saving level',les.save_current_level())
print('done actors',len(eas.get_all_level_actors()))
