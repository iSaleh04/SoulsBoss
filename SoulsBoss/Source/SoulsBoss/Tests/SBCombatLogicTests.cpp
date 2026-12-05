#include "Misc/AutomationTest.h"

#include "Combat/SBCombatTuning.h"
#include "Combat/SBHealthComponent.h"
#include "Combat/SBStaminaComponent.h"

IMPLEMENT_SIMPLE_AUTOMATION_TEST(FSBHealthComponentLogicTest, "SoulsBoss.Combat.Health", EAutomationTestFlags::EditorContext | EAutomationTestFlags::EngineFilter)
bool FSBHealthComponentLogicTest::RunTest(const FString& Parameters)
{
	USBHealthComponent* Health = NewObject<USBHealthComponent>(GetTransientPackage());
	Health->SetMaxHealth(100.0f, true);

	TestTrue(TEXT("full health initially"), Health->GetCurrentHealth() == 100.0f);
	const float Applied = Health->ApplyDamage(30.0f);
	TestEqual(TEXT("damage applied"), Applied, 30.0f);
	TestEqual(TEXT("health reduced"), Health->GetCurrentHealth(), 70.0f);
	TestFalse(TEXT("not dead at positive health"), Health->IsDead());

	Health->Heal(20.0f);
	TestEqual(TEXT("healing restores health"), Health->GetCurrentHealth(), 90.0f);
	Health->Heal(100.0f);
	TestEqual(TEXT("healing clamps at max"), Health->GetCurrentHealth(), 100.0f);

	Health->ApplyDamage(250.0f);
	TestEqual(TEXT("death clamps at zero"), Health->GetCurrentHealth(), 0.0f);
	TestTrue(TEXT("death state reached"), Health->IsDead());
	const float PostDeathDamage = Health->ApplyDamage(10.0f);
	TestEqual(TEXT("dead actors do not receive more damage"), PostDeathDamage, 0.0f);
	return true;
}

IMPLEMENT_SIMPLE_AUTOMATION_TEST(FSBStaminaComponentLogicTest, "SoulsBoss.Combat.Stamina", EAutomationTestFlags::EditorContext | EAutomationTestFlags::EngineFilter)
bool FSBStaminaComponentLogicTest::RunTest(const FString& Parameters)
{
	USBStaminaComponent* Stamina = NewObject<USBStaminaComponent>(GetTransientPackage());
	Stamina->SetMaxStamina(100.0f, true);
	Stamina->SetRegenerationParameters(20.0f, 0.5f);

	TestTrue(TEXT("can afford initial action"), Stamina->CanAfford(20.0f));
	TestTrue(TEXT("first consume succeeds"), Stamina->TryConsume(20.0f));
	TestEqual(TEXT("stamina reduced"), Stamina->GetCurrentStamina(), 80.0f);
	TestTrue(TEXT("second consume succeeds"), Stamina->TryConsume(80.0f));
	TestFalse(TEXT("empty stamina cannot afford another action"), Stamina->TryConsume(1.0f));

	Stamina->TickRegeneration(0.25f);
	TestEqual(TEXT("regeneration waits for delay"), Stamina->GetCurrentStamina(), 0.0f);
	Stamina->TickRegeneration(0.5f);
	TestEqual(TEXT("regeneration applies after delay"), Stamina->GetCurrentStamina(), 10.0f);
	Stamina->Restore(200.0f);
	TestEqual(TEXT("restore clamps at max"), Stamina->GetCurrentStamina(), 100.0f);
	return true;
}

IMPLEMENT_SIMPLE_AUTOMATION_TEST(FSBCombatTuningCsvTest, "SoulsBoss.Combat.TuningCsv", EAutomationTestFlags::EditorContext | EAutomationTestFlags::EngineFilter)
bool FSBCombatTuningCsvTest::RunTest(const FString& Parameters)
{
	const FSBCombatTuning Tuning = FSBCombatTuning::LoadFromCsv();
	TestEqual(TEXT("player max health loaded"), Tuning.MaxHealth, 100.0f);
	TestEqual(TEXT("player max stamina loaded"), Tuning.MaxStamina, 100.0f);
	TestEqual(TEXT("light attack A stamina cost loaded"), Tuning.LightAttackStaminaCostA, 12.0f);
	TestEqual(TEXT("light attack C damage loaded"), Tuning.LightAttackDamageC, 26.0f);
	TestEqual(TEXT("dodge cost loaded"), Tuning.DodgeStaminaCost, 20.0f);
	TestEqual(TEXT("input buffer loaded"), Tuning.InputBufferSeconds, 0.35f);
	TestTrue(TEXT("hit windows ordered"), Tuning.LightAttackHitStartFractionA < Tuning.LightAttackHitEndFractionA && Tuning.LightAttackHitEndFractionA <= Tuning.LightAttackCancelFractionA);
	TestTrue(TEXT("dodge i-frames inside dodge"), Tuning.DodgeIFramesStartSeconds >= 0.0f && Tuning.DodgeIFramesEndSeconds <= Tuning.DodgeDurationSeconds);
	TestTrue(TEXT("heal application before heal end"), Tuning.HealingApplyTimeSeconds < Tuning.HealingDurationSeconds);
	return true;
}
