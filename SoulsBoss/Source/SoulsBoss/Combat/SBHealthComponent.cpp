#include "SBHealthComponent.h"

USBHealthComponent::USBHealthComponent()
{
	PrimaryComponentTick.bCanEverTick = false;
}

float USBHealthComponent::ApplyDamage(float DamageAmount, AController* EventInstigator, AActor* DamageCauser)
{
	if (bDead || DamageAmount <= 0.0f)
	{
		return 0.0f;
	}

	const float OldHealth = CurrentHealth;
	const float AppliedDamage = FMath::Min(DamageAmount, CurrentHealth);
	CurrentHealth = FMath::Max(0.0f, CurrentHealth - DamageAmount);
	OnHealthChanged.Broadcast(CurrentHealth, MaxHealth, CurrentHealth - OldHealth);

	if (CurrentHealth <= 0.0f && !bDead)
	{
		bDead = true;
		OnDeath.Broadcast();
	}
	return AppliedDamage;
}

float USBHealthComponent::Heal(float HealAmount)
{
	if (bDead || HealAmount <= 0.0f)
	{
		return 0.0f;
	}

	const float OldHealth = CurrentHealth;
	CurrentHealth = FMath::Min(MaxHealth, CurrentHealth + HealAmount);
	const float AppliedHealing = CurrentHealth - OldHealth;
	if (AppliedHealing > 0.0f)
	{
		OnHealthChanged.Broadcast(CurrentHealth, MaxHealth, AppliedHealing);
	}
	return AppliedHealing;
}

void USBHealthComponent::ResetHealth()
{
	const float OldHealth = CurrentHealth;
	CurrentHealth = MaxHealth;
	bDead = false;
	if (!FMath::IsNearlyEqual(OldHealth, CurrentHealth))
	{
		OnHealthChanged.Broadcast(CurrentHealth, MaxHealth, CurrentHealth - OldHealth);
	}
}

void USBHealthComponent::SetMaxHealth(float NewMaxHealth, bool bFillToMax)
{
	MaxHealth = FMath::Max(1.0f, NewMaxHealth);
	CurrentHealth = FMath::Min(CurrentHealth, MaxHealth);
	if (bFillToMax)
	{
		CurrentHealth = MaxHealth;
		bDead = false;
	}
	OnHealthChanged.Broadcast(CurrentHealth, MaxHealth, 0.0f);
}
