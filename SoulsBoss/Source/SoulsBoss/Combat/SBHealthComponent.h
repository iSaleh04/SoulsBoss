#pragma once

#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "SBHealthComponent.generated.h"

DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FSBOnHealthChanged, float, NewHealth, float, MaxHealth, float, Delta);
DECLARE_DYNAMIC_MULTICAST_DELEGATE(FSBOnDeath);

UCLASS(ClassGroup=(SoulsBoss), meta=(BlueprintSpawnableComponent))
class SOULSBOSS_API USBHealthComponent : public UActorComponent
{
	GENERATED_BODY()

public:
	USBHealthComponent();

	UFUNCTION(BlueprintCallable, Category="SoulsBoss|Health")
	float ApplyDamage(float DamageAmount, AController* EventInstigator = nullptr, AActor* DamageCauser = nullptr);

	UFUNCTION(BlueprintCallable, Category="SoulsBoss|Health")
	float Heal(float HealAmount);

	UFUNCTION(BlueprintCallable, Category="SoulsBoss|Health")
	void ResetHealth();

	UFUNCTION(BlueprintCallable, BlueprintPure, Category="SoulsBoss|Health")
	bool IsDead() const { return bDead; }

	UFUNCTION(BlueprintCallable, BlueprintPure, Category="SoulsBoss|Health")
	float GetCurrentHealth() const { return CurrentHealth; }

	UFUNCTION(BlueprintCallable, BlueprintPure, Category="SoulsBoss|Health")
	float GetMaxHealth() const { return MaxHealth; }

	UFUNCTION(BlueprintCallable, Category="SoulsBoss|Health")
	void SetMaxHealth(float NewMaxHealth, bool bFillToMax = false);

	UPROPERTY(BlueprintAssignable, Category="SoulsBoss|Health")
	FSBOnHealthChanged OnHealthChanged;

	UPROPERTY(BlueprintAssignable, Category="SoulsBoss|Health")
	FSBOnDeath OnDeath;

protected:
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category="SoulsBoss|Health", meta=(ClampMin="1.0"))
	float MaxHealth = 100.0f;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="SoulsBoss|Health")
	float CurrentHealth = 100.0f;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="SoulsBoss|Health")
	bool bDead = false;
};
