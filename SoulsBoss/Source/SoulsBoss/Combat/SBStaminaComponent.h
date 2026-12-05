#pragma once

#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "SBStaminaComponent.generated.h"

DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FSBOnStaminaChanged, float, NewStamina, float, MaxStamina, float, Delta);

UCLASS(ClassGroup=(SoulsBoss), meta=(BlueprintSpawnableComponent))
class SOULSBOSS_API USBStaminaComponent : public UActorComponent
{
	GENERATED_BODY()

public:
	USBStaminaComponent();

	virtual void TickComponent(float DeltaTime, ELevelTick TickType, FActorComponentTickFunction* ThisTickFunction) override;

	UFUNCTION(BlueprintCallable, Category="SoulsBoss|Stamina")
	bool TryConsume(float Amount);

	UFUNCTION(BlueprintCallable, BlueprintPure, Category="SoulsBoss|Stamina")
	bool CanAfford(float Amount) const { return CurrentStamina >= Amount; }

	UFUNCTION(BlueprintCallable, Category="SoulsBoss|Stamina")
	void Restore(float Amount);

	UFUNCTION(BlueprintCallable, Category="SoulsBoss|Stamina")
	void ResetStamina();

	UFUNCTION(BlueprintCallable, Category="SoulsBoss|Stamina")
	void TickRegeneration(float DeltaSeconds);

	UFUNCTION(BlueprintCallable, BlueprintPure, Category="SoulsBoss|Stamina")
	float GetCurrentStamina() const { return CurrentStamina; }

	UFUNCTION(BlueprintCallable, BlueprintPure, Category="SoulsBoss|Stamina")
	float GetMaxStamina() const { return MaxStamina; }

	UFUNCTION(BlueprintCallable, Category="SoulsBoss|Stamina")
	void SetMaxStamina(float NewMaxStamina, bool bFillToMax = false);

	UFUNCTION(BlueprintCallable, Category="SoulsBoss|Stamina")
	void SetRegenerationParameters(float NewRegenPerSecond, float NewRegenDelay);

	UPROPERTY(BlueprintAssignable, Category="SoulsBoss|Stamina")
	FSBOnStaminaChanged OnStaminaChanged;

protected:
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category="SoulsBoss|Stamina", meta=(ClampMin="1.0"))
	float MaxStamina = 100.0f;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="SoulsBoss|Stamina")
	float CurrentStamina = 100.0f;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category="SoulsBoss|Stamina", meta=(ClampMin="0.0"))
	float RegenPerSecond = 24.0f;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category="SoulsBoss|Stamina", meta=(ClampMin="0.0"))
	float RegenDelay = 0.65f;

	float TimeSinceSpent = 999.0f;
};
