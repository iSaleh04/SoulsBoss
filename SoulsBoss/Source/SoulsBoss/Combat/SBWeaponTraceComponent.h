#pragma once

#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "SBWeaponTraceComponent.generated.h"

class ASBCharacterBase;

UCLASS(ClassGroup=(SoulsBoss), meta=(BlueprintSpawnableComponent))
class SOULSBOSS_API USBWeaponTraceComponent : public UActorComponent
{
	GENERATED_BODY()

public:
	USBWeaponTraceComponent();

	UFUNCTION(BlueprintCallable, Category="SoulsBoss|Combat")
	void ResetSwing();

	UFUNCTION(BlueprintCallable, Category="SoulsBoss|Combat")
	int32 SweepForHits(ASBCharacterBase* OwnerCharacter, float Damage);

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category="SoulsBoss|Combat", meta=(ClampMin="10.0"))
	float TraceDistance = 185.0f;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category="SoulsBoss|Combat", meta=(ClampMin="5.0"))
	float TraceRadius = 55.0f;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category="SoulsBoss|Combat")
	float ForwardOffset = 35.0f;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category="SoulsBoss|Combat")
	float UpOffset = 70.0f;

protected:
	UPROPERTY(Transient)
	TSet<TWeakObjectPtr<AActor>> ActorsHitThisSwing;
};
