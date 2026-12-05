#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Character.h"
#include "SBCharacterBase.generated.h"

class USBHealthComponent;

UCLASS()
class SOULSBOSS_API ASBCharacterBase : public ACharacter
{
	GENERATED_BODY()

public:
	ASBCharacterBase();

	virtual float TakeDamage(float DamageAmount, FDamageEvent const& DamageEvent, AController* EventInstigator, AActor* DamageCauser) override;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category="SoulsBoss|Combat")
	bool IsDead() const { return bDead; }

	UFUNCTION(BlueprintCallable, BlueprintPure, Category="SoulsBoss|Combat")
	virtual bool IsInvulnerable() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category="SoulsBoss|Combat")
	USBHealthComponent* GetHealthComponent() const { return HealthComponent; }

protected:
	virtual void HandleDeath();
	virtual void HandleHitReaction(float DamageAmount, AActor* DamageCauser);

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="SoulsBoss|Combat")
	TObjectPtr<USBHealthComponent> HealthComponent;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="SoulsBoss|Combat")
	bool bDead = false;
};
