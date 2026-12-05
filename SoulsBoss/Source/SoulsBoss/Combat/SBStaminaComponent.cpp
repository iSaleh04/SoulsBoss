#include "SBStaminaComponent.h"

USBStaminaComponent::USBStaminaComponent()
{
	PrimaryComponentTick.bCanEverTick = true;
}

void USBStaminaComponent::TickComponent(float DeltaTime, ELevelTick TickType, FActorComponentTickFunction* ThisTickFunction)
{
	Super::TickComponent(DeltaTime, TickType, ThisTickFunction);
	TickRegeneration(DeltaTime);
}

bool USBStaminaComponent::TryConsume(float Amount)
{
	if (Amount <= 0.0f)
	{
		return true;
	}
	if (!CanAfford(Amount))
	{
		return false;
	}

	const float OldStamina = CurrentStamina;
	CurrentStamina = FMath::Max(0.0f, CurrentStamina - Amount);
	TimeSinceSpent = 0.0f;
	OnStaminaChanged.Broadcast(CurrentStamina, MaxStamina, CurrentStamina - OldStamina);
	return true;
}

void USBStaminaComponent::Restore(float Amount)
{
	if (Amount <= 0.0f)
	{
		return;
	}
	const float OldStamina = CurrentStamina;
	CurrentStamina = FMath::Min(MaxStamina, CurrentStamina + Amount);
	if (!FMath::IsNearlyEqual(OldStamina, CurrentStamina))
	{
		OnStaminaChanged.Broadcast(CurrentStamina, MaxStamina, CurrentStamina - OldStamina);
	}
}

void USBStaminaComponent::ResetStamina()
{
	const float OldStamina = CurrentStamina;
	CurrentStamina = MaxStamina;
	TimeSinceSpent = 999.0f;
	if (!FMath::IsNearlyEqual(OldStamina, CurrentStamina))
	{
		OnStaminaChanged.Broadcast(CurrentStamina, MaxStamina, CurrentStamina - OldStamina);
	}
}

void USBStaminaComponent::TickRegeneration(float DeltaSeconds)
{
	TimeSinceSpent += DeltaSeconds;
	if (TimeSinceSpent < RegenDelay || CurrentStamina >= MaxStamina)
	{
		return;
	}
	Restore(RegenPerSecond * DeltaSeconds);
}

void USBStaminaComponent::SetMaxStamina(float NewMaxStamina, bool bFillToMax)
{
	MaxStamina = FMath::Max(1.0f, NewMaxStamina);
	CurrentStamina = FMath::Min(CurrentStamina, MaxStamina);
	if (bFillToMax)
	{
		CurrentStamina = MaxStamina;
	}
	OnStaminaChanged.Broadcast(CurrentStamina, MaxStamina, 0.0f);
}

void USBStaminaComponent::SetRegenerationParameters(float NewRegenPerSecond, float NewRegenDelay)
{
	RegenPerSecond = FMath::Max(0.0f, NewRegenPerSecond);
	RegenDelay = FMath::Max(0.0f, NewRegenDelay);
}
