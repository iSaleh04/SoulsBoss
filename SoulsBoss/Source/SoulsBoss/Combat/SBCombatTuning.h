#pragma once

#include "CoreMinimal.h"

struct SOULSBOSS_API FSBCombatTuning
{
	float MaxHealth = 100.0f;
	float MaxStamina = 100.0f;
	float StaminaRegenPerSecond = 24.0f;
	float StaminaRegenDelay = 0.65f;

	float LightAttackStaminaCostA = 12.0f;
	float LightAttackStaminaCostB = 13.0f;
	float LightAttackStaminaCostC = 16.0f;
	float LightAttackDamageA = 18.0f;
	float LightAttackDamageB = 20.0f;
	float LightAttackDamageC = 26.0f;

	float LightAttackHitStartFractionA = 0.30f;
	float LightAttackHitEndFractionA = 0.52f;
	float LightAttackCancelFractionA = 0.62f;
	float LightAttackHitStartFractionB = 0.30f;
	float LightAttackHitEndFractionB = 0.55f;
	float LightAttackCancelFractionB = 0.64f;
	float LightAttackHitStartFractionC = 0.34f;
	float LightAttackHitEndFractionC = 0.60f;
	float LightAttackCancelFractionC = 0.68f;

	float DodgeStaminaCost = 20.0f;
	float DodgeDistanceCm = 360.0f;
	float DodgeDurationSeconds = 0.38f;
	float DodgeIFramesStartSeconds = 0.04f;
	float DodgeIFramesEndSeconds = 0.30f;
	float InputBufferSeconds = 0.35f;

	float HealingCharges = 3.0f;
	float HealingAmount = 45.0f;
	float HealingApplyTimeSeconds = 0.75f;
	float HealingDurationSeconds = 1.133333f;
	float HitStunSeconds = 0.80f;

	float LockOnRangeCm = 1800.0f;
	float LockOnBreakRangeCm = 2200.0f;
	float TrainingDummyHealth = 240.0f;

	static FSBCombatTuning LoadFromCsv();
	static FString GetCsvPath();
};
