#include "SBWeaponTraceComponent.h"

#include "Characters/SBCharacterBase.h"
#include "Engine/World.h"
#include "GameFramework/Controller.h"
#include "Kismet/GameplayStatics.h"

USBWeaponTraceComponent::USBWeaponTraceComponent()
{
	PrimaryComponentTick.bCanEverTick = false;
}

void USBWeaponTraceComponent::ResetSwing()
{
	ActorsHitThisSwing.Reset();
}

int32 USBWeaponTraceComponent::SweepForHits(ASBCharacterBase* OwnerCharacter, float Damage)
{
	if (!OwnerCharacter || Damage <= 0.0f)
	{
		return 0;
	}
	UWorld* World = OwnerCharacter->GetWorld();
	if (!World)
	{
		return 0;
	}

	const FVector Forward = OwnerCharacter->GetActorForwardVector();
	const FVector Start = OwnerCharacter->GetActorLocation() + Forward * ForwardOffset + FVector(0.0f, 0.0f, UpOffset);
	const FVector End = Start + Forward * TraceDistance;
	const FCollisionShape Shape = FCollisionShape::MakeSphere(TraceRadius);
	FCollisionQueryParams Params(SCENE_QUERY_STAT(SBWeaponSweep), false, OwnerCharacter);

	TArray<FHitResult> Hits;
	World->SweepMultiByChannel(Hits, Start, End, FQuat::Identity, ECC_Pawn, Shape, Params);

	int32 NewHits = 0;
	for (const FHitResult& Hit : Hits)
	{
		AActor* HitActor = Hit.GetActor();
		if (!HitActor || HitActor == OwnerCharacter || ActorsHitThisSwing.Contains(HitActor))
		{
			continue;
		}
		ASBCharacterBase* HitCharacter = Cast<ASBCharacterBase>(HitActor);
		if (!HitCharacter)
		{
			continue;
		}

		ActorsHitThisSwing.Add(HitActor);
		UGameplayStatics::ApplyDamage(HitCharacter, Damage, OwnerCharacter->GetController(), OwnerCharacter, UDamageType::StaticClass());
		++NewHits;
	}
	return NewHits;
}
