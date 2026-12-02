# -*- coding: utf-8 -*-
"""Shared M1 review-character animation configuration."""

CHARS = {
 "Greystone": {
  "mesh": "/Game/ParagonGreystone/Characters/Heroes/Greystone/Meshes/Greystone",
  "base": "/Game/ParagonGreystone/Characters/Heroes/Greystone/Animations/",
  "clips": [
   ("Idle", "Idle", 0.0, 1.6),
   ("Jog forward", "Jog_Fwd", 0.0, 1.3),
   ("Pivot 180", "Jog_Fwd_Pivot180", 0.0, 2.4),
   ("Light attack PrimaryA", "Attack_PrimaryA", 0.0, 1.67),
   ("Heavy attack RMB", "Attack_RMB", 0.0, 3.03),
   ("Hit reaction", "HitReact_Front", 0.0, 0.8),
   ("Stun start", "Stun_Start", 0.0, 2.53),
   ("Death", "Death", 0.0, 1.2),
  ]},
 "Kwang": {
  "mesh": "/Game/ParagonKwang/Characters/Heroes/Kwang/Meshes/Kwang_GDC",
  "base": "/Game/ParagonKwang/Characters/Heroes/Kwang/Animations/",
  "clips": [
   ("Idle", "Idle", 0.0, 1.6),
   ("Jog forward", "Jog_Fwd", 0.0, 1.77),
   ("Pivot 180", "Jog_Fwd_Pivot180", 0.0, 2.2),
   ("Light attack A", "PrimaryAttack_A_Slow", 0.0, 1.2),
   ("Light attack D", "PrimaryAttack_D_Slow", 0.0, 1.47),
   ("Ability RMB", "Ability_RMB", 0.0, 2.0),
   ("Hit reaction", "Hitreact_Fwd", 0.0, 0.8),
   ("Death", "Death_Bwd", 0.0, 2.17),
  ]},
 "Sevarog": {
  "mesh": "/Game/ParagonSevarog/Characters/Heroes/Sevarog/Meshes/Sevarog",
  "base": "/Game/ParagonSevarog/Characters/Heroes/Sevarog/Animations/",
  "clips": [
   ("Idle", "Idle", 0.0, 1.6),
   ("Jog forward", "Jog_Fwd", 0.0, 2.0),
   ("Pivot 180", "Jog_Fwd_Pivot_180", 0.0, 1.07),
   ("Swing 1", "Swing1_Return2Idle", 0.0, 2.0),
   ("Swing 2", "Swing2_Return2Idle", 0.0, 2.53),
   ("Ultimate swing", "Ultimate_Swing_120fps", 0.0, 2.63),
   ("Hit reaction", "Hitreact_Front", 0.0, 1.77),
   ("Death", "Death_front", 0.0, 0.97),
  ]},
 "Grux": {
  "mesh": "/Game/ParagonGrux/Characters/Heroes/Grux/Meshes/Grux",
  "base": "/Game/ParagonGrux/Characters/Heroes/Grux/Animations/",
  "clips": [
   ("Idle", "Idle", 0.0, 1.6),
   ("Jog forward", "Jog_Fwd", 0.0, 1.53),
   ("Pivot 180", "Jog_Fwd_Pivot180", 0.0, 1.1),
   ("Light attack LA", "PrimaryAttack_LA", 0.0, 1.13),
   ("Four strikes", "PrimaryAttack_FourStrikes", 0.0, 3.7),
   ("Ultimate roar", "Ultimate_Roar", 0.0, 1.4),
   ("Hit reaction", "HitReact_Front", 0.0, 0.87),
   ("Death", "Death_A", 0.0, 1.67),
  ]},
}
