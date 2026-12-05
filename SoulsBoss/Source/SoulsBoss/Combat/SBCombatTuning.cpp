#include "SBCombatTuning.h"

#include "Misc/FileHelper.h"
#include "Misc/Paths.h"

namespace
{
	void ApplyValue(FSBCombatTuning& T, const FString& Key, float Value)
	{
		if (Key == TEXT("MaxHealth")) T.MaxHealth = Value;
		else if (Key == TEXT("MaxStamina")) T.MaxStamina = Value;
		else if (Key == TEXT("StaminaRegenPerSecond")) T.StaminaRegenPerSecond = Value;
		else if (Key == TEXT("StaminaRegenDelay")) T.StaminaRegenDelay = Value;
		else if (Key == TEXT("LightAttackStaminaCostA")) T.LightAttackStaminaCostA = Value;
		else if (Key == TEXT("LightAttackStaminaCostB")) T.LightAttackStaminaCostB = Value;
		else if (Key == TEXT("LightAttackStaminaCostC")) T.LightAttackStaminaCostC = Value;
		else if (Key == TEXT("LightAttackDamageA")) T.LightAttackDamageA = Value;
		else if (Key == TEXT("LightAttackDamageB")) T.LightAttackDamageB = Value;
		else if (Key == TEXT("LightAttackDamageC")) T.LightAttackDamageC = Value;
		else if (Key == TEXT("LightAttackHitStartFractionA")) T.LightAttackHitStartFractionA = Value;
		else if (Key == TEXT("LightAttackHitEndFractionA")) T.LightAttackHitEndFractionA = Value;
		else if (Key == TEXT("LightAttackCancelFractionA")) T.LightAttackCancelFractionA = Value;
		else if (Key == TEXT("LightAttackHitStartFractionB")) T.LightAttackHitStartFractionB = Value;
		else if (Key == TEXT("LightAttackHitEndFractionB")) T.LightAttackHitEndFractionB = Value;
		else if (Key == TEXT("LightAttackCancelFractionB")) T.LightAttackCancelFractionB = Value;
		else if (Key == TEXT("LightAttackHitStartFractionC")) T.LightAttackHitStartFractionC = Value;
		else if (Key == TEXT("LightAttackHitEndFractionC")) T.LightAttackHitEndFractionC = Value;
		else if (Key == TEXT("LightAttackCancelFractionC")) T.LightAttackCancelFractionC = Value;
		else if (Key == TEXT("DodgeStaminaCost")) T.DodgeStaminaCost = Value;
		else if (Key == TEXT("DodgeDistanceCm")) T.DodgeDistanceCm = Value;
		else if (Key == TEXT("DodgeDurationSeconds")) T.DodgeDurationSeconds = Value;
		else if (Key == TEXT("DodgeIFramesStartSeconds")) T.DodgeIFramesStartSeconds = Value;
		else if (Key == TEXT("DodgeIFramesEndSeconds")) T.DodgeIFramesEndSeconds = Value;
		else if (Key == TEXT("InputBufferSeconds")) T.InputBufferSeconds = Value;
		else if (Key == TEXT("HealingCharges")) T.HealingCharges = Value;
		else if (Key == TEXT("HealingAmount")) T.HealingAmount = Value;
		else if (Key == TEXT("HealingApplyTimeSeconds")) T.HealingApplyTimeSeconds = Value;
		else if (Key == TEXT("HealingDurationSeconds")) T.HealingDurationSeconds = Value;
		else if (Key == TEXT("HitStunSeconds")) T.HitStunSeconds = Value;
		else if (Key == TEXT("LockOnRangeCm")) T.LockOnRangeCm = Value;
		else if (Key == TEXT("LockOnBreakRangeCm")) T.LockOnBreakRangeCm = Value;
		else if (Key == TEXT("TrainingDummyHealth")) T.TrainingDummyHealth = Value;
	}
}

FString FSBCombatTuning::GetCsvPath()
{
	return FPaths::Combine(FPaths::ProjectDir(), TEXT("Data/player_combat.csv"));
}

FSBCombatTuning FSBCombatTuning::LoadFromCsv()
{
	FSBCombatTuning Tuning;
	FString Text;
	if (!FFileHelper::LoadFileToString(Text, *GetCsvPath()))
	{
		return Tuning;
	}

	TArray<FString> Lines;
	Text.ParseIntoArrayLines(Lines);
	for (FString Line : Lines)
	{
		Line.TrimStartAndEndInline();
		if (Line.IsEmpty() || Line.StartsWith(TEXT("#")))
		{
			continue;
		}

		FString Key;
		FString ValueString;
		if (!Line.Split(TEXT(","), &Key, &ValueString))
		{
			continue;
		}
		Key.TrimStartAndEndInline();
		ValueString.TrimStartAndEndInline();
		if (Key.IsEmpty() || Key.Equals(TEXT("key"), ESearchCase::IgnoreCase))
		{
			continue;
		}
		ApplyValue(Tuning, Key, FCString::Atof(*ValueString));
	}
	return Tuning;
}
