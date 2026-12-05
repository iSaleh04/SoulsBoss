#include "SBCharacterBase.h"

#include "Combat/SBHealthComponent.h"
#include "GameFramework/CharacterMovementComponent.h"

ASBCharacterBase::ASBCharacterBase()
{
	PrimaryActorTick.bCanEverTick = true;
	HealthComponent = CreateDefaultSubobject<USBHealthComponent>(TEXT("HealthComponent"));
}

float ASBCharacterBase::TakeDamage(float DamageAmount, FDamageEvent const& DamageEvent, AController* EventInstigator, AActor* DamageCauser)
{
	if (!HealthComponent || IsInvulnerable() || IsDead())
	{
		return 0.0f;
	}

	const float AppliedDamage = HealthComponent->ApplyDamage(DamageAmount, EventInstigator, DamageCauser);
	if (AppliedDamage <= 0.0f)
	{
		return 0.0f;
	}

	if (HealthComponent->IsDead())
	{
		HandleDeath();
	}
	else
	{
		HandleHitReaction(AppliedDamage, DamageCauser);
	}
	return AppliedDamage;
}

bool ASBCharacterBase::IsInvulnerable() const
{
	return false;
}

void ASBCharacterBase::HandleDeath()
{
	bDead = true;
	if (UCharacterMovementComponent* Movement = GetCharacterMovement())
	{
		Movement->StopMovementImmediately();
		Movement->DisableMovement();
	}
}

void ASBCharacterBase::HandleHitReaction(float DamageAmount, AActor* DamageCauser)
{
}
