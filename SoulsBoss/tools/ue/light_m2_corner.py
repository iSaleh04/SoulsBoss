# -*- coding: utf-8 -*-
"""Idempotent lighting pass for L_M2_BeautySlice.

Applies every step up to FINAL_STEP; Saved/m2_light_step.txt overrides it for A/B iteration.
Each step includes the previous ones.
All added actors are labelled M2L_* so re-runs replace them. Geometry, camera, and pack assets are untouched.
"""
import os
import unreal

MAP = '/Game/SoulsBoss/Maps/L_M2_BeautySlice'
FINAL_STEP = 11
_override = os.path.join(unreal.Paths.project_saved_dir(), 'm2_light_step.txt')
STEP = int(open(_override).read().strip()) if os.path.exists(_override) else FINAL_STEP

les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
if not world.get_path_name().startswith(MAP + '.'):
    les.load_level(MAP)

V = lambda x, y, z: unreal.Vector(float(x), float(y), float(z))
R = lambda p, y, r=0.0: unreal.Rotator(pitch=float(p), yaw=float(y), roll=float(r))
LC = lambda r, g, b: unreal.LinearColor(r=float(r), g=float(g), b=float(b), a=1.0)
C = lambda r, g, b: unreal.Color(r=int(r), g=int(g), b=int(b), a=255)

actors = {a.get_actor_label(): a for a in eas.get_all_level_actors()}
for label, a in list(actors.items()):
    if label.startswith('M2L_'):
        eas.destroy_actor(a)
        del actors[label]


def comp(actor, cls):
    return actor.get_component_by_class(cls.static_class())


def spawn(cls, label, loc, rot):
    a = eas.spawn_actor_from_class(cls.static_class(), loc, rot, False)
    a.set_actor_label(label)
    return a


def setp(c, **kw):
    for k, v in kw.items():
        c.set_editor_property(k, v)


fog = comp(actors['Interior_Low_Fog'], unreal.ExponentialHeightFogComponent)
sky = comp(actors['Dim_Cool_SkyLight'], unreal.SkyLightComponent)
key = comp(actors['Key_Statue_Warm_Light'], unreal.PointLightComponent)
torches = [comp(a, unreal.PointLightComponent) for l, a in actors.items() if l.startswith('Torch_')]
pp_actor = next(a for a in actors.values() if isinstance(a, unreal.PostProcessVolume))

# Baseline as found before this pass (restored first so every step is reproducible).
setp(fog, fog_density=0.02, fog_inscattering_luminance=LC(0, 0, 0), volumetric_fog_albedo=C(255, 255, 255),
     volumetric_fog_extinction_scale=1.0)
setp(sky, intensity=0.5)
for t in torches:
    setp(t, intensity=5000.0, attenuation_radius=1000.0, volumetric_scattering_intensity=4.0)
    setp(t, light_color=C(255, 173, 93))
setp(key, intensity=650.0, attenuation_radius=700.0, volumetric_scattering_intensity=0.7, light_color=C(255, 124, 60))

# Step 1: cool atmosphere. The corner is open on two sides, so distant fog must stay almost black or the void
# reads as a blue sky wall; volumetric fog near the player is lit by the lights themselves.
if STEP >= 1:
    setp(fog, fog_inscattering_luminance=LC(0.006, 0.009, 0.018), volumetric_fog_albedo=C(205, 220, 255),
         volumetric_fog_extinction_scale=2.0, volumetric_fog_distance=3000.0)

# Step 2: cold moonlight entering through the open side of the hall, toward the walled corner.
if STEP >= 2:
    moon = spawn(unreal.DirectionalLight, 'M2L_Moonlight', V(1800, 1800, 900), R(-32, 225))
    mc = comp(moon, unreal.DirectionalLightComponent)
    setp(mc, intensity=2.0, cast_shadows=True, volumetric_scattering_intensity=3.0)
    setp(mc, light_color=C(150, 180, 255))
    mc.set_mobility(unreal.ComponentMobility.MOVABLE)

# Step 3: focused overhead shrine light so the statue is the clear focal point.
if STEP >= 3:
    shrine = spawn(unreal.SpotLight, 'M2L_Statue_Shrine_Spot', V(1120, 1120, 470), R(-90, 0))
    sc = comp(shrine, unreal.SpotLightComponent)
    setp(sc, intensity_units=unreal.LightUnits.CANDELAS, intensity=120.0, attenuation_radius=900.0,
         inner_cone_angle=14.0, outer_cone_angle=26.0, cast_shadows=True, volumetric_scattering_intensity=2.0,
         light_color=C(255, 222, 175))
    sc.set_mobility(unreal.ComponentMobility.MOVABLE)

# Step 4: less saturated firelight, stronger shrine, and slightly lifted shadow detail.
if STEP >= 4:
    for t in torches:
        setp(t, light_color=C(255, 190, 135))
    setp(sc, intensity=320.0)
    s = pp_actor.settings
    s.local_exposure_shadow_contrast_scale = 0.75
    s.override_local_exposure_shadow_contrast_scale = True
    pp_actor.set_editor_property('settings', s)
else:
    s = pp_actor.settings
    s.override_local_exposure_shadow_contrast_scale = False
    pp_actor.set_editor_property('settings', s)

# Step 5: keep the open side of the hall dark; moon haze only near the light, not a flat blue wall.
if STEP >= 5:
    setp(mc, volumetric_scattering_intensity=1.2)

# Step 6: firelight closer to neutral so stone keeps its grey; warmth stays in the flames and the shrine.
if STEP >= 6:
    for t in torches:
        setp(t, light_color=C(255, 205, 165), intensity=4000.0)
    setp(key, intensity=420.0, light_color=C(255, 172, 120))

# Step 7 (needs expand_m2_corner.py): the closed far walls are backlit by the moon, so a dim cool wash
# stands in for moonlight bouncing off the floor. Shadowless to stay cheap.
if STEP >= 7:
    setp(mc, intensity=4.0)
    for label, loc, yaw in (('M2L_FarWall_North_Wash', V(1500, 1700, 460), 90), ('M2L_FarWall_East_Wash', V(1700, 1500, 460), 0)):
        w = spawn(unreal.SpotLight, label, loc, R(-18, yaw))
        wc = comp(w, unreal.SpotLightComponent)
        setp(wc, intensity_units=unreal.LightUnits.CANDELAS, intensity=150.0, attenuation_radius=2200.0,
             inner_cone_angle=30.0, outer_cone_angle=60.0, cast_shadows=False, volumetric_scattering_intensity=0.0,
             light_color=C(140, 165, 230))
        wc.set_mobility(unreal.ComponentMobility.MOVABLE)

# Step 8: slightly brighter overall and warmer: fire back toward amber, moon closer to neutral silver.
s = pp_actor.settings
s.auto_exposure_bias = 0.4 if STEP >= 8 else 0.0
pp_actor.set_editor_property('settings', s)
if STEP >= 8:
    for t in torches:
        setp(t, light_color=C(255, 192, 140), intensity=5000.0)
    setp(key, intensity=520.0, light_color=C(255, 160, 100))
    setp(mc, light_color=C(185, 195, 225))
    for a in eas.get_all_level_actors():
        if a.get_actor_label().startswith('M2L_FarWall_'):
            setp(comp(a, unreal.SpotLightComponent), light_color=C(175, 180, 210))

# Step 9 (needs expand_m2_corner.py): pack torches on the solid segments of the far walls give the depth
# warm landmarks. Yaw follows the existing torches (wall normal +X -> 90, +Y -> 180). Middle segments hold arches.
if STEP >= 9:
    torch_cls = unreal.load_object(None, '/Game/MedievalDungeon/Blueprints/BP_Torch.BP_Torch')
    for label, loc, yaw in (('East_A', V(2945, 300, 205), -90), ('East_B', V(2945, 2700, 205), -90),
                            ('North_A', V(300, 2945, 205), 0), ('North_B', V(2700, 2945, 205), 0)):
        t = eas.spawn_actor_from_object(torch_cls, loc, R(0, yaw), False)
        t.set_actor_label('M2L_Torch_Far_' + label)
        tc = comp(t, unreal.PointLightComponent)
        setp(tc, intensity=4500.0, attenuation_radius=1000.0, volumetric_scattering_intensity=4.0, light_color=C(255, 192, 140))
    for a in eas.get_all_level_actors():
        if a.get_actor_label().startswith('M2L_FarWall_'):
            setp(comp(a, unreal.SpotLightComponent), intensity=90.0)

# Step 10: visible moon shafts through the far-wall windows. The hall is enclosed now, so stronger volumetric
# scattering no longer turns the open void into a flat blue wall.
if STEP >= 10:
    setp(mc, volumetric_scattering_intensity=5.0)
    setp(fog, volumetric_fog_extinction_scale=3.0)

# Step 11: two shadowed moon spots placed outside the nearest window pairs, so the window bars cut defined
# shafts into the fog instead of a uniform haze.
if STEP >= 11:
    for label, loc, yaw in (('East', V(3350, 2100, 760), 180), ('North', V(2100, 3350, 760), -90)):
        w = spawn(unreal.SpotLight, 'M2L_Window_Shaft_' + label, loc, R(-38, yaw))
        wc = comp(w, unreal.SpotLightComponent)
        setp(wc, intensity_units=unreal.LightUnits.CANDELAS, intensity=900.0, attenuation_radius=2600.0,
             inner_cone_angle=8.0, outer_cone_angle=16.0, cast_shadows=True, volumetric_scattering_intensity=6.0,
             light_color=C(185, 200, 235))
        wc.set_mobility(unreal.ComponentMobility.MOVABLE)

print('applied step', STEP)
print('save', les.save_current_level())
