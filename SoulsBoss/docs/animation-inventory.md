# M1 — جرد حركات شخصيات Paragon المرشحة

مصدر البيانات: Asset Registry داخل المحرر، وليس أسماء الملفات فقط. `Root Motion` هنا هو خيار الحركة نفسه (`bEnableRootMotion`) كما تراه Unreal.

## Greystone

- الحزمة: `/Game/ParagonGreystone` — موجودة، وفيها 1736 أصلاً مسجلاً.
- المجسم الأساسي المستخدم في الجرد: `/Game/ParagonGreystone/Characters/Heroes/Greystone/Meshes/Greystone`.
- عظمة `root`: موجودة؛ parent العظمة `pelvis` هو `root`.
- AnimSequence: **154**؛ AnimMontage جاهز: **4**؛ BlendSpace/AimOffset: **10**.
- الحركات التي فيها `bEnableRootMotion=True`: **0** من 154؛ الحركات التي في مسار `root` إزاحة أو دوران فعلي: **2**.

### توزيع الأسماء حسب البادئة

| المجموعة | العدد |
|---|---:|
| `Attack` | 36 |
| `Jog` | 32 |
| `TravelMode` | 17 |
| `AimOffsets` | 15 |
| `Jump` | 9 |
| `Emote` | 8 |
| `Ability` | 6 |
| `HitReact` | 4 |
| `Spin` | 4 |
| `Turn` | 4 |
| `Ultimate` | 3 |
| `CardCast` | 2 |
| `Cast` | 2 |
| `RMB` | 2 |
| `Stun` | 2 |
| `Bound` | 1 |
| `Death` | 1 |
| `Deflect` | 1 |
| `Idle` | 1 |
| `LevelStart` | 1 |
| `Recall` | 1 |
| `Respawn` | 1 |
| `Travelmode` | 1 |

### كل الحركات

| الحركة | المدة (ث) | الإطارات | RM مفعّل | حركة Root فعلية | أقصى إزاحة Root (سم) | أقصى دوران Root (درجة) | Additive |
|---|---:|---:|---|---|---:|---:|---|
| `Ability_E` | 1.267 | 39 | لا | لا | 0.0 | 0.0 |  |
| `Ability_E_MSA` | 1.267 | 39 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Ability_Q` | 0.933 | 29 | لا | لا | 0.0 | 0.0 |  |
| `Ability_R` | 1.867 | 113 | لا | لا | 0.0 | 0.0 |  |
| `Ability_Ultimate` | 4.367 | 132 | لا | نعم | 4099.7 | 0.0 |  |
| `Ability_Ultimate_FrozenPose` | 0.033 | 1 | لا | لا | 0.0 | 0.0 |  |
| `AimOffsets/Idle_AO_CC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_CD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_CU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LBC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LBD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LBU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RBC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RBD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RBU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Attack_A_Fast` | 0.600 | 19 | لا | لا | 0.0 | 0.0 |  |
| `Attack_A_Fast_MSA` | 0.600 | 19 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Attack_A_Med` | 0.800 | 49 | لا | لا | 0.0 | 0.0 |  |
| `Attack_A_Med_MSA` | 0.800 | 49 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Attack_A_Slow` | 0.800 | 25 | لا | لا | 0.0 | 0.0 |  |
| `Attack_A_Slow_MSA` | 0.800 | 25 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Attack_A_Slow_Recovery` | 0.833 | 51 | لا | لا | 0.0 | 0.0 |  |
| `Attack_A_Slow_Recovery_MSA` | 0.833 | 51 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Attack_B_Fast` | 0.600 | 19 | لا | لا | 0.0 | 0.0 |  |
| `Attack_B_Fast_MSA` | 0.600 | 19 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Attack_B_Med` | 1.333 | 81 | لا | لا | 0.0 | 0.0 |  |
| `Attack_B_Med_MSA` | 1.333 | 81 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Attack_B_Slow` | 0.800 | 25 | لا | لا | 0.0 | 0.0 |  |
| `Attack_B_Slow_MSA` | 0.800 | 25 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Attack_B_Slow_Recovery` | 0.500 | 31 | لا | لا | 0.0 | 0.0 |  |
| `Attack_B_Slow_Recovery_MSA` | 0.500 | 31 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Attack_C_Fast` | 0.600 | 19 | لا | لا | 0.0 | 0.0 |  |
| `Attack_C_Fast_MSA` | 0.600 | 19 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Attack_C_Med` | 1.867 | 113 | لا | لا | 0.0 | 0.0 |  |
| `Attack_C_Med_MSA` | 1.867 | 113 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Attack_C_Slow` | 0.800 | 25 | لا | لا | 0.0 | 0.0 |  |
| `Attack_C_Slow_MSA` | 0.800 | 25 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Attack_C_Slow_Recovery` | 0.633 | 39 | لا | لا | 0.0 | 0.0 |  |
| `Attack_C_Slow_Recovery_MSA` | 0.633 | 39 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Attack_D_Fast` | 0.600 | 19 | لا | لا | 0.0 | 0.0 |  |
| `Attack_D_Fast_MSA` | 0.600 | 19 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Attack_D_Med` | 0.800 | 49 | لا | لا | 0.0 | 0.0 |  |
| `Attack_D_Med_MSA` | 0.800 | 49 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Attack_D_Slow` | 0.800 | 25 | لا | لا | 0.0 | 0.0 |  |
| `Attack_D_Slow_MSA` | 0.800 | 25 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Attack_D_Slow_Recovery` | 0.500 | 31 | لا | لا | 0.0 | 0.0 |  |
| `Attack_D_Slow_Recovery_MSA` | 0.500 | 31 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Attack_PrimaryA` | 1.667 | 101 | لا | لا | 0.0 | 0.0 |  |
| `Attack_PrimaryB` | 1.400 | 85 | لا | لا | 0.0 | 0.0 |  |
| `Attack_PrimaryC` | 1.867 | 113 | لا | لا | 0.0 | 0.0 |  |
| `Attack_RMB` | 3.033 | 92 | لا | لا | 0.0 | 0.0 |  |
| `Bound` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `CardCast` | 0.600 | 19 | لا | لا | 0.0 | 0.0 |  |
| `CardCast_MSA` | 0.833 | 26 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Cast` | 1.133 | 35 | لا | لا | 0.0 | 0.0 |  |
| `Cast_MSA` | 1.133 | 35 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Death` | 1.200 | 37 | لا | لا | 0.0 | 0.0 |  |
| `Deflect_InPlace` | 1.133 | 35 | لا | لا | 0.0 | 0.0 |  |
| `Emote_EpicRiff` | 9.600 | 289 | لا | لا | 0.0 | 0.0 |  |
| `Emote_EpicRiff_Intro` | 3.167 | 96 | لا | لا | 0.0 | 0.0 |  |
| `Emote_EpicRiff_Loop` | 1.433 | 44 | لا | لا | 0.0 | 0.0 |  |
| `Emote_EpicRiff_Outro` | 5.000 | 151 | لا | لا | 0.0 | 0.0 |  |
| `Emote_Master_SwordPlay_T3` | 8.333 | 251 | لا | لا | 0.0 | 0.0 |  |
| `Emote_OooLaLa_T3` | 9.167 | 276 | لا | لا | 0.0 | 0.0 |  |
| `Emote_Taunt_BringItOn_T1` | 6.267 | 189 | لا | لا | 0.0 | 0.0 |  |
| `Emote_Taunt_SwordPoint_T1` | 3.800 | 115 | لا | نعم | 70.2 | 0.0 |  |
| `HitReact_Back` | 0.800 | 25 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `HitReact_Front` | 0.800 | 25 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `HitReact_Left` | 0.800 | 25 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `HitReact_Right` | 0.800 | 25 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Idle` | 29.967 | 900 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Bwd` | 1.300 | 40 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Bwd_Circle_Left` | 1.300 | 40 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Bwd_Circle_Right` | 1.300 | 40 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Bwd_Pivot180` | 3.300 | 100 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Bwd_Start` | 2.367 | 72 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Bwd_Stop` | 1.833 | 56 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Downhill_Bwd` | 0.667 | 21 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Downhill_Fwd` | 0.667 | 21 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Downhill_Left` | 0.667 | 21 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Downhill_Right` | 0.667 | 21 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd` | 1.300 | 40 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd_Circle_Left` | 1.300 | 40 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd_Circle_Right` | 1.300 | 40 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd_Pivot180` | 3.000 | 91 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd_Start` | 2.800 | 85 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd_Stop` | 2.500 | 76 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Left` | 1.300 | 40 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Left_Circle_Left` | 1.300 | 40 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Left_Circle_Right` | 1.300 | 40 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Left_Pivot180` | 2.500 | 76 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Left_Start` | 2.467 | 75 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Left_Stop` | 2.233 | 68 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Right` | 1.300 | 40 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Right_Circle_Left` | 1.300 | 40 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Right_Circle_Right` | 1.300 | 40 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Right_Pivot180` | 2.833 | 86 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Right_Start` | 2.233 | 68 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Right_Stop` | 2.333 | 71 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Uphill_Bwd` | 0.667 | 21 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Uphill_Fwd` | 0.667 | 21 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Uphill_Left` | 0.667 | 21 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Uphill_Right` | 0.667 | 21 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Apex` | 0.233 | 8 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Fall` | 1.200 | 37 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Land` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Melee` | 1.067 | 65 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Melee_MSA` | 1.067 | 65 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Jump_pad` | 2.000 | 61 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Recovery` | 0.733 | 23 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Recovery_Additive` | 0.733 | 23 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Jump_Start` | 0.367 | 12 | لا | لا | 0.0 | 0.0 |  |
| `LevelStart` | 5.000 | 151 | لا | لا | 0.0 | 0.0 |  |
| `Recall` | 13.433 | 404 | لا | لا | 0.0 | 0.0 |  |
| `Respawn` | 0.933 | 29 | لا | لا | 0.0 | 0.0 |  |
| `RMB_Targeting` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `RMB_Targeting_MSA` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Spin_Jog_Bwd2Fwd_CCW` | 4.633 | 140 | لا | لا | 0.0 | 0.0 |  |
| `Spin_Jog_Bwd2Fwd_CW` | 2.533 | 77 | لا | لا | 0.0 | 0.0 |  |
| `Spin_Jog_Fwd2Bwd_CCW` | 3.067 | 93 | لا | لا | 0.0 | 0.0 |  |
| `Spin_Jog_Fwd2Bwd_CW` | 3.133 | 95 | لا | لا | 0.0 | 0.0 |  |
| `Stun_Idle` | 12.300 | 370 | لا | لا | 0.0 | 0.0 |  |
| `Stun_Start` | 2.533 | 77 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Bwd` | 1.067 | 33 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Bwd_Circle_Left` | 1.067 | 33 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Bwd_Circle_Right` | 1.067 | 33 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Bwd_Pivot180` | 2.033 | 62 | لا | لا | 0.0 | 0.0 |  |
| `Travelmode_Bwd_Start` | 1.100 | 34 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Bwd_Stop` | 1.567 | 48 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Downhill_Bwd` | 0.533 | 17 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Downhill_Fwd` | 0.533 | 17 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Fwd` | 1.067 | 33 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Fwd_Circle_Left` | 1.067 | 33 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Fwd_Circle_Right` | 1.067 | 33 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Fwd_Pivot180` | 2.733 | 83 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Fwd_Start` | 1.933 | 59 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Fwd_Stop` | 2.967 | 90 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Left` | 1.067 | 33 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Right` | 1.067 | 33 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Uphill_Bwd` | 0.533 | 17 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Uphill_Fwd` | 0.533 | 17 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Left_180` | 2.200 | 67 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Left_90` | 1.967 | 60 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Right_180` | 2.200 | 67 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Right_90` | 1.967 | 60 | لا | لا | 0.0 | 0.0 |  |
| `Ultimate_Entry` | 0.967 | 30 | لا | لا | 0.0 | 0.0 |  |
| `Ultimate_Part1` | 1.667 | 51 | لا | لا | 0.0 | 0.0 |  |
| `Ultimate_Part2` | 2.267 | 69 | لا | لا | 0.0 | 0.0 |  |

### Montages الجاهزة

- `/Game/ParagonGreystone/Characters/Heroes/Greystone/Animations/Attack_PrimaryA_Montage`
- `/Game/ParagonGreystone/Characters/Heroes/Greystone/Animations/Attack_PrimaryB_Montage`
- `/Game/ParagonGreystone/Characters/Heroes/Greystone/Animations/Attack_PrimaryC_Montage`
- `/Game/ParagonGreystone/Characters/Heroes/Greystone/Animations/LevelStart_Montage`

## Kwang

- الحزمة: `/Game/ParagonKwang` — موجودة، وفيها 1603 أصلاً مسجلاً.
- المجسم الأساسي المستخدم في الجرد: `/Game/ParagonKwang/Characters/Heroes/Kwang/Meshes/Kwang_GDC`.
- عظمة `root`: موجودة؛ parent العظمة `pelvis` هو `root`.
- AnimSequence: **177**؛ AnimMontage جاهز: **5**؛ BlendSpace/AimOffset: **12**.
- الحركات التي فيها `bEnableRootMotion=True`: **0** من 177؛ الحركات التي في مسار `root` إزاحة أو دوران فعلي: **0**.

### توزيع الأسماء حسب البادئة

| المجموعة | العدد |
|---|---:|
| `Jog` | 42 |
| `Sprint` | 24 |
| `AimOffsets` | 23 |
| `Ability` | 21 |
| `Emote` | 10 |
| `Jump` | 10 |
| `Idle` | 8 |
| `PrimaryAttack` | 8 |
| `Turn` | 8 |
| `FrontEndPose` | 4 |
| `Hitreact` | 4 |
| `Knockback` | 2 |
| `Recall` | 2 |
| `Stun` | 2 |
| `TravelMode` | 2 |
| `TurnInPlace` | 2 |
| `Bound` | 1 |
| `Cast` | 1 |
| `Death` | 1 |
| `LaunchPad` | 1 |
| `LevelStart` | 1 |

### كل الحركات

| الحركة | المدة (ث) | الإطارات | RM مفعّل | حركة Root فعلية | أقصى إزاحة Root (سم) | أقصى دوران Root (درجة) | Additive |
|---|---:|---:|---|---|---:|---:|---|
| `Ability_Q_Catch` | 1.167 | 36 | لا | لا | 0.0 | 0.0 |  |
| `Ability_Q_Catch_MSA` | 1.167 | 36 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Ability_Q_Jog_Bwd` | 1.467 | 45 | لا | لا | 0.0 | 0.0 |  |
| `Ability_Q_Jog_Fwd` | 1.767 | 54 | لا | لا | 0.0 | 0.0 |  |
| `Ability_Q_Jog_Fwd_MSA` | 1.767 | 54 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Ability_Q_Jog_Left` | 1.467 | 45 | لا | لا | 0.0 | 0.0 |  |
| `Ability_Q_Jog_Right` | 1.533 | 47 | لا | لا | 0.0 | 0.0 |  |
| `Ability_Q_SwordInWorld_Pose` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `Ability_Q_SwordInWorld_Pose_MSA` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Ability_Q_Targeting` | 3.533 | 107 | لا | لا | 0.0 | 0.0 |  |
| `Ability_Q_Targeting_Intro` | 0.633 | 20 | لا | لا | 0.0 | 0.0 |  |
| `Ability_Q_Targeting_Intro_MSA` | 0.633 | 20 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Ability_Q_Targeting_MSA` | 3.533 | 107 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Ability_Q_Throw` | 2.500 | 76 | لا | لا | 0.0 | 0.0 |  |
| `Ability_R` | 1.867 | 57 | لا | لا | 0.0 | 0.0 |  |
| `Ability_R_Intro` | 1.533 | 47 | لا | لا | 0.0 | 0.0 |  |
| `Ability_R_Intro_SwordInWorld` | 1.533 | 47 | لا | لا | 0.0 | 0.0 |  |
| `Ability_RMB` | 2.000 | 61 | لا | لا | 0.0 | 0.0 |  |
| `Ability_RMB_MSA` | 2.000 | 61 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Ability_RMB_NoSword` | 1.000 | 31 | لا | لا | 0.0 | 0.0 |  |
| `Ability_RMB_NoSword_MSA` | 1.000 | 31 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `AimOffsets/Ability_Q_Targeting_LeanLeft` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Ability_Q_Targeting_LeanRight` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Ability_Q_Targeting_Slope_Default` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Ability_Q_Targeting_Slope_Downhill` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Ability_Q_Targeting_Slope_Uphill` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Ability_Q_Targeting_Slope_UphillLeft` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Ability_Q_Targeting_Slope_UphillRight` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_CC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_CC_Pose` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `AimOffsets/Idle_AO_CD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_CU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LBC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LBD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LBU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RBC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RBD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RBU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Bound` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `Cast` | 0.967 | 30 | لا | لا | 0.0 | 0.0 |  |
| `Death_Bwd` | 2.167 | 66 | لا | لا | 0.0 | 0.0 |  |
| `Emote_DeepBreath` | 17.900 | 538 | لا | لا | 0.0 | 0.0 |  |
| `Emote_DeepBreath_Intro` | 5.167 | 156 | لا | لا | 0.0 | 0.0 |  |
| `Emote_DeepBreath_Loop` | 9.000 | 271 | لا | لا | 0.0 | 0.0 |  |
| `Emote_DeepBreath_Outro` | 3.733 | 113 | لا | لا | 0.0 | 0.0 |  |
| `Emote_Laugh` | 4.567 | 138 | لا | لا | 0.0 | 0.0 |  |
| `Emote_RallyUp` | 9.167 | 276 | لا | لا | 0.0 | 0.0 |  |
| `Emote_RallyUp_Intro` | 0.533 | 17 | لا | لا | 0.0 | 0.0 |  |
| `Emote_RallyUp_Loop` | 7.567 | 228 | لا | لا | 0.0 | 0.0 |  |
| `Emote_RallyUp_Outro` | 1.067 | 33 | لا | لا | 0.0 | 0.0 |  |
| `Emote_SwordPoint_M1` | 10.000 | 301 | لا | لا | 0.0 | 0.0 |  |
| `FrontEndPose` | 8.667 | 261 | لا | لا | 0.0 | 0.0 |  |
| `FrontEndPose_01` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `FrontEndPose_02` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `FrontEndPose_03` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `Hitreact_Bwd` | 0.800 | 25 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Hitreact_Fwd` | 0.800 | 25 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Hitreact_Left` | 0.800 | 25 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Hitreact_Right` | 0.800 | 25 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Idle` | 8.667 | 261 | لا | لا | 0.0 | 0.0 |  |
| `Idle_Additive` | 8.667 | 261 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Idle_FacePose` | 0.033 | 1 | لا | لا | 0.0 | 0.0 |  |
| `Idle_Noise` | 4.200 | 127 | لا | لا | 0.0 | 0.0 |  |
| `Idle_TravelMode` | 9.667 | 291 | لا | لا | 0.0 | 0.0 |  |
| `Idle_TravelMode_Additive` | 9.667 | 291 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Idle_TravelMode_Corrective` | 9.667 | 291 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Idle_TravelMode_SwordPosition` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Bwd` | 1.467 | 45 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Bwd_CircleLeft` | 1.467 | 45 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Bwd_CircleRight` | 1.467 | 45 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Bwd_Downhill` | 0.933 | 29 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Bwd_noWep` | 1.467 | 45 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Jog_Bwd_Pivot180` | 2.667 | 81 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Bwd_Start` | 1.800 | 55 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Bwd_Stop` | 4.667 | 141 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Bwd_Uphill` | 0.867 | 27 | لا | لا | 0.0 | 0.0 |  |
| `Jog_BwdToFwd_Spin_ccw` | 2.100 | 64 | لا | لا | 0.0 | 0.0 |  |
| `Jog_BwdToFwd_Spin_cw` | 1.933 | 59 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd` | 1.767 | 54 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd_CircleLeft` | 1.767 | 54 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd_CircleRight` | 1.767 | 54 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd_Downhill` | 0.533 | 17 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd_noWep` | 1.767 | 54 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Jog_Fwd_Pivot180` | 3.100 | 94 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd_Start` | 2.467 | 75 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd_Stop` | 4.767 | 144 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd_Uphill` | 1.133 | 35 | لا | لا | 0.0 | 0.0 |  |
| `Jog_FwdToBwd_Spin_ccw` | 1.833 | 56 | لا | لا | 0.0 | 0.0 |  |
| `Jog_FwdToBwd_Spin_cw` | 1.967 | 60 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Left` | 1.467 | 45 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Left_CircleLeft` | 1.467 | 45 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Left_CircleRight` | 1.467 | 45 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Left_Downhill` | 1.467 | 45 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Left_noWep` | 1.467 | 45 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Jog_Left_Pivot180` | 2.500 | 76 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Left_Start` | 2.067 | 63 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Left_Stop` | 4.667 | 141 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Left_Uphill` | 1.467 | 45 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Right` | 1.533 | 47 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Right_CircleLeft` | 1.533 | 47 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Right_CircleRight` | 1.533 | 47 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Right_Downhill` | 0.533 | 17 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Right_noWep` | 1.533 | 47 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Jog_Right_Pivot180` | 2.300 | 70 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Right_Start` | 2.100 | 64 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Right_Stop` | 4.667 | 141 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Right_Uphill` | 1.133 | 35 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Strafe_Left` | 1.767 | 54 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Strafe_Right` | 1.767 | 54 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Apex` | 0.267 | 9 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Land` | 0.200 | 7 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Recovery` | 4.233 | 128 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Recovery_Additive` | 4.233 | 128 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Jump_Start` | 0.300 | 10 | لا | لا | 0.0 | 0.0 |  |
| `Jump_TravelMode_Apex` | 0.267 | 9 | لا | لا | 0.0 | 0.0 |  |
| `Jump_TravelMode_Land` | 0.200 | 7 | لا | لا | 0.0 | 0.0 |  |
| `Jump_TravelMode_Recovery` | 4.233 | 128 | لا | لا | 0.0 | 0.0 |  |
| `Jump_TravelMode_Recovery_Additive` | 4.233 | 128 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Jump_TravelMode_Start` | 0.300 | 10 | لا | لا | 0.0 | 0.0 |  |
| `Knockback_Bwd` | 2.033 | 62 | لا | لا | 0.0 | 0.0 |  |
| `Knockback_Fwd` | 2.033 | 62 | لا | لا | 0.0 | 0.0 |  |
| `LaunchPad` | 2.000 | 61 | لا | لا | 0.0 | 0.0 |  |
| `LevelStart` | 4.967 | 150 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_A_Slow` | 1.200 | 37 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_A_Slow_Recovery` | 0.933 | 29 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_Air` | 1.033 | 32 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_B_Slow` | 1.267 | 39 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_B_Slow_Recovery` | 0.733 | 23 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_C_Slow` | 1.267 | 39 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_C_Slow_Recovery` | 0.967 | 30 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_D_Slow` | 1.467 | 45 | لا | لا | 0.0 | 0.0 |  |
| `Recall` | 9.300 | 280 | لا | لا | 0.0 | 0.0 |  |
| `Recall_SwordInWorld` | 8.533 | 257 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Bwd` | 0.933 | 29 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Bwd_CircleLeft` | 0.933 | 29 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Bwd_CircleRight` | 0.933 | 29 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Bwd_Pivot180` | 2.033 | 62 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Bwd_Start` | 1.867 | 57 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Bwd_Stop` | 2.300 | 70 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_BwdToFwd_Spin_CCW` | 2.533 | 77 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_BwdToFwd_Spin_CW` | 2.833 | 86 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Fwd` | 1.000 | 31 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Fwd_CircleLeft` | 1.000 | 31 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Fwd_CircleRight` | 1.000 | 31 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Fwd_Downhill` | 0.467 | 15 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Fwd_Pivot180` | 2.200 | 67 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Fwd_Start` | 1.900 | 58 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Fwd_Stop` | 2.333 | 71 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Fwd_Uphill` | 0.933 | 29 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_FwdToBwd_Spin_CCW` | 2.533 | 77 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_FwdToBwd_Spin_CW` | 2.567 | 78 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Left_Pivot180` | 1.900 | 58 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Left_Start` | 1.867 | 57 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Left_Stop` | 2.500 | 76 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Right_Pivot180` | 1.933 | 59 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Right_Start` | 1.900 | 58 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Right_Stop` | 1.933 | 59 | لا | لا | 0.0 | 0.0 |  |
| `Stun_Loop` | 2.000 | 61 | لا | لا | 0.0 | 0.0 |  |
| `Stun_Start` | 0.500 | 16 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Start` | 1.667 | 51 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Start_MSA` | 1.667 | 51 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Turn_Left_180` | 4.200 | 127 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Left_180_TravelMode` | 2.667 | 81 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Left_90` | 4.133 | 125 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Left_90_TravelMode` | 2.333 | 71 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Right_180` | 3.533 | 107 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Right_180_TravelMode` | 2.667 | 81 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Right_90` | 3.300 | 100 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Right_90_TravelMode` | 2.667 | 81 | لا | لا | 0.0 | 0.0 |  |
| `TurnInPlace_Left_Fast` | 5.000 | 151 | لا | لا | 0.0 | 0.0 |  |
| `TurnInPlace_Zero` | 5.033 | 152 | لا | لا | 0.0 | 0.0 |  |

### Montages الجاهزة

- `/Game/ParagonKwang/Characters/Heroes/Kwang/Animations/LevelStart_Montage`
- `/Game/ParagonKwang/Characters/Heroes/Kwang/Animations/PrimaryAttack_A_Slow_Montage`
- `/Game/ParagonKwang/Characters/Heroes/Kwang/Animations/PrimaryAttack_B_Slow_Montage`
- `/Game/ParagonKwang/Characters/Heroes/Kwang/Animations/PrimaryAttack_C_Slow_Montage`
- `/Game/ParagonKwang/Characters/Heroes/Kwang/Animations/PrimaryAttack_D_Slow_Montage`

## Sevarog

- الحزمة: `/Game/ParagonSevarog` — موجودة، وفيها 1071 أصلاً مسجلاً.
- المجسم الأساسي المستخدم في الجرد: `/Game/ParagonSevarog/Characters/Heroes/Sevarog/Meshes/Sevarog`.
- عظمة `root`: موجودة؛ parent العظمة `pelvis` هو `root`.
- AnimSequence: **144**؛ AnimMontage جاهز: **3**؛ BlendSpace/AimOffset: **10**.
- الحركات التي فيها `bEnableRootMotion=True`: **0** من 144؛ الحركات التي في مسار `root` إزاحة أو دوران فعلي: **2**.

### توزيع الأسماء حسب البادئة

| المجموعة | العدد |
|---|---:|
| `Swing` | 29 |
| `AimOffsets` | 20 |
| `Jog` | 11 |
| `Jump` | 9 |
| `Sprint` | 9 |
| `Travel` | 9 |
| `Soul` | 7 |
| `Ultimate` | 7 |
| `Emote` | 5 |
| `Hitreact` | 4 |
| `Run` | 4 |
| `Stage` | 4 |
| `Turn` | 4 |
| `Walk` | 4 |
| `Stun` | 3 |
| `Idle` | 2 |
| `Knock` | 2 |
| `Bound` | 1 |
| `Cast` | 1 |
| `Death` | 1 |
| `FrontEndPose` | 1 |
| `LaunchPad` | 1 |
| `LevelStart` | 1 |
| `Recall` | 1 |
| `SelectScreen` | 1 |
| `Speedburst` | 1 |
| `Subjugation` | 1 |
| `Victory` | 1 |

### كل الحركات

| الحركة | المدة (ث) | الإطارات | RM مفعّل | حركة Root فعلية | أقصى إزاحة Root (سم) | أقصى دوران Root (درجة) | Additive |
|---|---:|---:|---|---|---:|---:|---|
| `AimOffsets/Idle_AO_CC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_CD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_CU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LBC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LBD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LBU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RBC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RBD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RBU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_CC_pose` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `AimOffsets/Idle_LBC_pose` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `AimOffsets/Idle_LC_pose` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `AimOffsets/Idle_RBC_pose` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `AimOffsets/Idle_RC_pose` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `Bound` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `Cast` | 1.300 | 40 | لا | لا | 0.0 | 0.0 |  |
| `Death_front` | 0.967 | 29 | لا | لا | 0.0 | 0.0 |  |
| `Emote_Boogie` | 8.167 | 246 | لا | لا | 0.0 | 0.0 |  |
| `Emote_Clap_T1` | 6.200 | 187 | لا | لا | 0.0 | 0.0 |  |
| `Emote_Pointing_MC_T3` | 9.667 | 291 | لا | لا | 0.0 | 0.0 |  |
| `Emote_Pull_MC_T1` | 9.333 | 281 | لا | لا | 0.0 | 0.0 |  |
| `Emote_Thriller` | 7.233 | 218 | لا | لا | 0.0 | 0.0 |  |
| `FrontEndPose` | 8.900 | 268 | لا | لا | 0.0 | 0.0 |  |
| `Hitreact_Back` | 1.900 | 57 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Hitreact_Front` | 1.767 | 53 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Hitreact_Left` | 1.967 | 59 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Hitreact_Right` | 1.567 | 47 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Idle` | 8.900 | 267 | لا | لا | 0.4 | 0.0 |  |
| `Idle_additive` | 8.900 | 267 | لا | لا | 0.4 | 0.0 |  |
| `Jog_Bwd` | 9.000 | 270 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Bwd_Pivot_180` | 1.067 | 32 | لا | نعم | 22.3 | 0.0 |  |
| `Jog_Fwd` | 9.000 | 270 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Jog_Fwd_Circle_Lt` | 9.000 | 270 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd_Circle_Rt` | 9.000 | 270 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd_Downhill` | 9.000 | 270 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd_Pivot_180` | 1.067 | 32 | لا | نعم | 2.8 | 0.0 |  |
| `Jog_Fwd_Pose` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd_Uphill` | 9.000 | 270 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Left` | 9.000 | 270 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Right` | 9.000 | 270 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Apex` | 0.300 | 9 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Jump_Fall_Loop` | 1.000 | 30 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Land` | 0.167 | 5 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Jump_Landing` | 3.333 | 100 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Mid` | 3.333 | 100 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Recovery` | 0.767 | 23 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Recovery_MSA` | 0.767 | 23 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Jump_Recovery_NonAdditive` | 0.767 | 23 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Jump_Start` | 0.233 | 7 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Knock_back` | 2.667 | 80 | لا | لا | 0.0 | 0.0 |  |
| `Knock_back_bwd` | 2.667 | 80 | لا | لا | 0.0 | 0.0 |  |
| `LaunchPad` | 2.167 | 66 | لا | لا | 0.0 | 0.0 |  |
| `LevelStart` | 5.000 | 151 | لا | لا | 0.0 | 0.0 |  |
| `Recall` | 8.000 | 241 | لا | لا | 0.0 | 0.0 |  |
| `Run_Bwd` | 1.600 | 48 | لا | لا | 0.0 | 0.0 |  |
| `Run_Fwd` | 1.600 | 48 | لا | لا | 0.0 | 0.0 |  |
| `Run_Left` | 1.600 | 48 | لا | لا | 0.0 | 0.0 |  |
| `Run_Right` | 1.600 | 48 | لا | لا | 0.0 | 0.0 |  |
| `SelectScreen_Start` | 3.667 | 111 | لا | لا | 0.0 | 0.0 |  |
| `Soul_Siphon` | 1.833 | 55 | لا | لا | 0.0 | 0.0 |  |
| `Soul_Siphon_Targeting` | 0.367 | 11 | لا | لا | 0.0 | 0.0 |  |
| `Soul_Siphon_Targeting_Loop` | 1.533 | 46 | لا | لا | 0.0 | 0.0 |  |
| `Soul_Siphon_Targeting_Loop_MSA` | 1.533 | 46 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Soul_Siphon_Targeting_MSA` | 0.367 | 11 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Soul_Siphon_Targeting_pose` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `Soul_Siphon_Targeting_pose_MSA` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Speedburst` | 1.267 | 38 | لا | لا | 0.0 | 0.0 |  |
| `Sprint` | 1.600 | 48 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Bwd` | 4.000 | 120 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Fwd` | 4.000 | 120 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Fwd_Circle_Lt` | 4.000 | 120 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Fwd_Circle_Rt` | 4.000 | 120 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Fwd_Downhill` | 4.000 | 120 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Fwd_Uphill` | 4.000 | 120 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Lt` | 4.000 | 120 | لا | لا | 0.0 | 0.0 |  |
| `Sprint_Rt` | 4.000 | 120 | لا | لا | 0.0 | 0.0 |  |
| `Stage_1` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `Stage_2` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `Stage_3` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `Stage_4` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `Stun_End` | 0.733 | 23 | لا | لا | 0.0 | 0.0 |  |
| `Stun_Loop` | 2.033 | 61 | لا | لا | 0.0 | 0.0 |  |
| `Stun_Start` | 1.700 | 51 | لا | لا | 0.0 | 0.0 |  |
| `Subjugation` | 2.867 | 86 | لا | لا | 0.0 | 0.0 |  |
| `Swing1_120fps` | 1.000 | 120 | لا | لا | 0.0 | 0.0 |  |
| `Swing1_FAST_120fps` | 0.600 | 72 | لا | لا | 0.0 | 0.0 |  |
| `Swing1_FAST_v2` | 0.533 | 161 | لا | لا | 0.0 | 0.0 |  |
| `Swing1_Medium` | 1.133 | 341 | لا | لا | 0.0 | 0.0 |  |
| `Swing1_Return2Idle` | 2.000 | 601 | لا | لا | 0.0 | 0.0 |  |
| `Swing1_Return2Idle_120fps` | 2.100 | 252 | لا | لا | 0.0 | 0.0 |  |
| `Swing1_Slow` | 1.700 | 511 | لا | لا | 0.0 | 0.0 |  |
| `Swing1_Slow_120fps` | 1.500 | 180 | لا | لا | 0.0 | 0.0 |  |
| `Swing1Start_120fps` | 0.333 | 40 | لا | لا | 0.0 | 0.0 |  |
| `Swing2_120fps` | 1.000 | 120 | لا | لا | 0.0 | 0.0 |  |
| `Swing2_FAST_120fps` | 0.600 | 72 | لا | لا | 0.0 | 0.0 |  |
| `Swing2_FAST_v2` | 0.533 | 161 | لا | لا | 0.0 | 0.0 |  |
| `Swing2_Medium` | 1.133 | 341 | لا | لا | 0.0 | 0.0 |  |
| `Swing2_Return2Idle` | 2.533 | 761 | لا | لا | 0.0 | 0.0 |  |
| `Swing2_Return2Idle_120fps` | 2.867 | 344 | لا | لا | 0.0 | 0.0 |  |
| `Swing2_Slow` | 1.700 | 511 | لا | لا | 0.0 | 0.0 |  |
| `Swing2_Slow_120fps` | 1.533 | 184 | لا | لا | 0.0 | 0.0 |  |
| `Swing3_120fps` | 1.000 | 120 | لا | لا | 0.0 | 0.0 |  |
| `Swing3_FAST_120fps` | 0.800 | 96 | لا | لا | 0.0 | 0.0 |  |
| `Swing3_FAST_v2` | 0.533 | 161 | لا | لا | 0.0 | 0.0 |  |
| `Swing3_Medium` | 1.133 | 341 | لا | لا | 0.0 | 0.0 |  |
| `Swing3_Return2Idle` | 1.233 | 371 | لا | لا | 0.0 | 0.0 |  |
| `Swing3_Return2Idle_120fps` | 0.867 | 104 | لا | لا | 0.0 | 0.0 |  |
| `Swing3_Return2Idle_Medium` | 1.267 | 38 | لا | لا | 0.0 | 0.0 |  |
| `Swing3_Slow` | 1.700 | 511 | لا | لا | 0.0 | 0.0 |  |
| `Swing3_Slow_120fps` | 1.500 | 180 | لا | لا | 0.0 | 0.0 |  |
| `Swing_In_Air` | 1.600 | 481 | لا | لا | 0.0 | 0.0 |  |
| `Swing_In_Air_120fps` | 1.833 | 220 | لا | لا | 0.0 | 0.0 |  |
| `Swing_loop_pose_additive` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Travel_Mode_Bwd_Start` | 1.200 | 36 | لا | لا | 0.0 | 0.0 |  |
| `Travel_Mode_Bwd_Start_MSA` | 1.200 | 36 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Travel_Mode_Idle` | 8.900 | 267 | لا | لا | 0.4 | 0.0 |  |
| `Travel_Mode_Idle_Hover_Left` | 8.900 | 267 | لا | لا | 0.4 | 0.0 |  |
| `Travel_Mode_Idle_Hover_Rt` | 8.900 | 267 | لا | لا | 0.4 | 0.0 |  |
| `Travel_Mode_Start` | 1.200 | 36 | لا | لا | 0.0 | 0.0 |  |
| `Travel_Mode_Start_InPlace` | 1.500 | 45 | لا | لا | 0.0 | 0.0 |  |
| `Travel_Mode_Start_InPlace_MSA` | 1.500 | 45 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Travel_Mode_Start_MSA` | 1.200 | 36 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Turn_Lt_180` | 2.000 | 60 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Lt_90` | 1.733 | 52 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Rt_180` | 2.000 | 60 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Rt_90` | 1.733 | 52 | لا | لا | 0.0 | 0.0 |  |
| `Ultimate_Swing_120fps` | 2.633 | 316 | لا | لا | 0.0 | 0.0 |  |
| `Ultimate_Targeting` | 0.867 | 26 | لا | لا | 0.0 | 0.0 |  |
| `Ultimate_Targeting_Loop` | 2.233 | 67 | لا | لا | 0.0 | 0.0 |  |
| `Ultimate_Targeting_Loop_MSA` | 2.233 | 67 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Ultimate_Targeting_MSA` | 0.867 | 26 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Ultimate_Targeting_pose` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `Ultimate_Targeting_poseMSA` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Victory_Emote` | 23.000 | 691 | لا | لا | 0.0 | 0.0 |  |
| `Walk_Bwd` | 1.600 | 48 | لا | لا | 0.0 | 0.0 |  |
| `Walk_Fwd` | 1.600 | 48 | لا | لا | 0.0 | 0.0 |  |
| `Walk_Left` | 1.600 | 48 | لا | لا | 0.0 | 0.0 |  |
| `Walk_Right` | 1.600 | 48 | لا | لا | 0.0 | 0.0 |  |

### Montages الجاهزة

- `/Game/ParagonSevarog/Characters/Heroes/Sevarog/Animations/LevelStart_Montage`
- `/Game/ParagonSevarog/Characters/Heroes/Sevarog/Animations/Swing1_Medium_Montage`
- `/Game/ParagonSevarog/Characters/Heroes/Sevarog/Animations/Swing2_Medium_Montage`

## Grux

- الحزمة: `/Game/ParagonGrux` — موجودة، وفيها 1406 أصلاً مسجلاً.
- المجسم الأساسي المستخدم في الجرد: `/Game/ParagonGrux/Characters/Heroes/Grux/Meshes/Grux`.
- عظمة `root`: موجودة؛ parent العظمة `pelvis` هو `root`.
- AnimSequence: **108**؛ AnimMontage جاهز: **6**؛ BlendSpace/AimOffset: **7**.
- الحركات التي فيها `bEnableRootMotion=True`: **0** من 108؛ الحركات التي في مسار `root` إزاحة أو دوران فعلي: **2**.

### توزيع الأسماء حسب البادئة

| المجموعة | العدد |
|---|---:|
| `AimOffsets` | 15 |
| `Run` | 12 |
| `PrimaryAttack` | 11 |
| `TravelMode` | 11 |
| `Jog` | 10 |
| `Emote` | 8 |
| `Jump` | 7 |
| `Turn` | 6 |
| `HitReact` | 4 |
| `Knock` | 3 |
| `Death` | 2 |
| `Stampede` | 2 |
| `Ultimate` | 2 |
| `Attack` | 1 |
| `Bound` | 1 |
| `Cast` | 1 |
| `DoublePain` | 1 |
| `Ears` | 1 |
| `FrontEndPose` | 1 |
| `Gruxx` | 1 |
| `Idle` | 1 |
| `JumpApex` | 1 |
| `LaunchPad` | 1 |
| `LevelStart` | 1 |
| `Recall` | 1 |
| `Respawn` | 1 |
| `SelectScreen` | 1 |
| `Stun` | 1 |

### كل الحركات

| الحركة | المدة (ث) | الإطارات | RM مفعّل | حركة Root فعلية | أقصى إزاحة Root (سم) | أقصى دوران Root (درجة) | Additive |
|---|---:|---:|---|---|---:|---:|---|
| `AimOffsets/Idle_AO_CC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_CD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_CU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LBC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `AimOffsets/Idle_AO_LBD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `AimOffsets/Idle_AO_LBU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `AimOffsets/Idle_AO_LC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_LU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RBC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `AimOffsets/Idle_AO_RBD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `AimOffsets/Idle_AO_RBU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `AimOffsets/Idle_AO_RC` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RD` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `AimOffsets/Idle_AO_RU` | 0.033 | 2 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Attack_Melee_Air` | 1.000 | 30 | لا | لا | 0.0 | 0.0 |  |
| `Bound` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `Cast` | 0.967 | 30 | لا | لا | 0.0 | 0.0 |  |
| `Death_A` | 1.667 | 50 | لا | لا | 0.0 | 0.0 |  |
| `Death_B` | 1.633 | 49 | لا | لا | 0.0 | 0.0 |  |
| `DoublePain` | 0.867 | 27 | لا | لا | 0.0 | 0.0 |  |
| `Ears_Still` | 0.033 | 2 | لا | لا | 0.0 | 0.0 |  |
| `Emote_BackScratch_T3` | 9.167 | 276 | لا | لا | 0.0 | 0.0 |  |
| `Emote_BackScratch_T3_RubyGrux` | 9.167 | 276 | لا | لا | 0.0 | 0.0 |  |
| `Emote_Master_BattleCry_T3` | 7.500 | 226 | لا | لا | 0.0 | 0.0 |  |
| `Emote_Skywalk` | 5.467 | 165 | لا | لا | 0.0 | 0.0 |  |
| `Emote_Skywalk_Intro` | 1.167 | 36 | لا | لا | 0.0 | 0.0 |  |
| `Emote_Skywalk_Loop` | 2.733 | 83 | لا | لا | 0.0 | 0.0 |  |
| `Emote_Skywalk_Outro` | 1.567 | 48 | لا | لا | 0.0 | 0.0 |  |
| `Emote_Taunt_FootSlide_T1` | 5.667 | 171 | لا | لا | 0.0 | 0.0 |  |
| `FrontEndPose` | 24.333 | 731 | لا | لا | 0.0 | 0.0 |  |
| `Gruxx_Ultimate_Noise_Additive` | 1.167 | 35 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `HitReact_Back` | 0.867 | 26 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `HitReact_Front` | 0.867 | 26 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `HitReact_Left` | 0.867 | 26 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `HitReact_Right` | 0.867 | 26 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Idle` | 24.333 | 731 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Bwd` | 1.533 | 46 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Bwd_Pivot180` | 1.367 | 41 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd` | 1.533 | 46 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Fwd_Pivot180` | 1.100 | 33 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Lft` | 1.533 | 46 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Lft_Combat` | 1.533 | 46 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Lft_Pivot180` | 1.300 | 39 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Rgt` | 1.533 | 46 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Rgt_Combat` | 1.533 | 46 | لا | لا | 0.0 | 0.0 |  |
| `Jog_Rt_Pivot180` | 1.533 | 46 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Fall` | 1.333 | 40 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Land` | 0.900 | 27 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Land_Additive` | 0.900 | 27 | لا | لا | 0.0 | 0.0 | AAT_LocalSpaceBase |
| `Jump_Loop` | 1.333 | 40 | لا | لا | 0.0 | 0.0 |  |
| `Jump_Mid` | 0.300 | 9 | لا | نعم | 4.8 | 0.0 |  |
| `Jump_Start` | 0.333 | 10 | لا | نعم | 14.6 | 0.0 |  |
| `Jump_Up` | 0.333 | 10 | لا | لا | 0.0 | 0.0 |  |
| `JumpApex` | 0.200 | 6 | لا | لا | 0.0 | 0.0 |  |
| `Knock_Back` | 2.000 | 61 | لا | لا | 0.0 | 0.0 |  |
| `Knock_Back_Bwd` | 2.000 | 60 | لا | لا | 0.0 | 0.0 |  |
| `Knock_Up` | 2.000 | 60 | لا | لا | 0.0 | 0.0 |  |
| `LaunchPad` | 2.000 | 61 | لا | لا | 0.0 | 0.0 |  |
| `LevelStart` | 5.000 | 151 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_FourStrikes` | 3.700 | 111 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_LA` | 1.133 | 171 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_LA_Fast` | 0.633 | 96 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_LA_Recovery` | 0.833 | 26 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_LB` | 1.067 | 32 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_RA` | 1.133 | 171 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_RA_Fast` | 0.633 | 96 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_RA_Recovery` | 0.833 | 26 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_RA_Recovery_Moving` | 1.433 | 44 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_RB` | 0.867 | 26 | لا | لا | 0.0 | 0.0 |  |
| `PrimaryAttack_Start` | 0.567 | 17 | لا | لا | 0.0 | 0.0 |  |
| `Recall` | 8.000 | 240 | لا | لا | 0.0 | 0.0 |  |
| `Respawn` | 1.033 | 25 | لا | لا | 0.0 | 0.0 |  |
| `Run_Bwd` | 1.533 | 46 | لا | لا | 0.0 | 0.0 |  |
| `Run_Bwd_Start` | 1.300 | 39 | لا | لا | 0.0 | 0.0 |  |
| `Run_Bwd_Stop` | 0.600 | 18 | لا | لا | 0.0 | 0.0 |  |
| `Run_Fwd` | 1.533 | 46 | لا | لا | 0.0 | 0.0 |  |
| `Run_Fwd_Start` | 1.033 | 31 | لا | لا | 0.0 | 0.0 |  |
| `Run_Fwd_Stop` | 0.533 | 16 | لا | لا | 0.0 | 0.0 |  |
| `Run_Lft` | 1.533 | 46 | لا | لا | 0.0 | 0.0 |  |
| `Run_Lft_Start` | 1.033 | 31 | لا | لا | 0.0 | 0.0 |  |
| `Run_Lft_Stop` | 0.733 | 22 | لا | لا | 0.0 | 0.0 |  |
| `Run_Rt` | 1.533 | 46 | لا | لا | 0.0 | 0.0 |  |
| `Run_Rt_Start` | 1.267 | 38 | لا | لا | 0.0 | 0.0 |  |
| `Run_Rt_Stop` | 0.767 | 23 | لا | لا | 0.0 | 0.0 |  |
| `SelectScreen_Emote` | 5.400 | 162 | لا | لا | 0.0 | 0.0 |  |
| `Stampede` | 0.700 | 22 | لا | لا | 0.0 | 0.0 |  |
| `Stampede_Knockup` | 1.533 | 47 | لا | لا | 0.0 | 0.0 |  |
| `Stun_Idle` | 5.233 | 157 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Bwd` | 1.200 | 36 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Bwd_Pivot180` | 0.933 | 28 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Bwd_Stop` | 1.133 | 34 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Fwd` | 1.200 | 36 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Fwd_Pivot180` | 2.100 | 63 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Fwd_Stop` | 1.167 | 35 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Idle` | 10.300 | 309 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Lft` | 1.200 | 36 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Rgt` | 1.200 | 36 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Start` | 0.833 | 25 | لا | لا | 0.0 | 0.0 |  |
| `TravelMode_Start_MSA` | 0.833 | 25 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |
| `Turn_Left_135` | 1.167 | 35 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Left_180` | 1.167 | 35 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Left_90` | 1.167 | 35 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Right_135` | 1.167 | 35 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Right_180` | 1.167 | 35 | لا | لا | 0.0 | 0.0 |  |
| `Turn_Right_90` | 1.167 | 35 | لا | لا | 0.0 | 0.0 |  |
| `Ultimate_Roar` | 1.400 | 43 | لا | لا | 0.0 | 0.0 |  |
| `Ultimate_Roar_MSA` | 1.400 | 43 | لا | لا | 0.0 | 0.0 | AAT_RotationOffsetMeshSpace |

### Montages الجاهزة

- `/Game/ParagonGrux/Characters/Heroes/Grux/Animations/LevelStart_Montage`
- `/Game/ParagonGrux/Characters/Heroes/Grux/Animations/PrimaryAttack_FourStrikes_Montage`
- `/Game/ParagonGrux/Characters/Heroes/Grux/Animations/PrimaryAttack_LA_Fast_Montage`
- `/Game/ParagonGrux/Characters/Heroes/Grux/Animations/PrimaryAttack_LA_Montage`
- `/Game/ParagonGrux/Characters/Heroes/Grux/Animations/PrimaryAttack_RA_Fast_Montage`
- `/Game/ParagonGrux/Characters/Heroes/Grux/Animations/PrimaryAttack_RA_Montage`
