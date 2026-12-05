#pragma once

#include "CoreMinimal.h"
#include "Characters/SBCharacterBase.h"
#include "SBTrainingDummy.generated.h"

class UAnimSequence;

UCLASS()
class SOULSBOSS_API ASBTrainingDummy : public ASBCharacterBase
{
	GENERATED_BODY()

public:
	ASBTrainingDummy();

	virtual void BeginPlay() override;
	virtual void Tick(float DeltaSeconds) override;

protected:
	virtual void HandleDeath() override;
	virtual void HandleHitReaction(float DamageAmount, AActor* DamageCauser) override;

	UAnimSequence* LoadDummySequence(const TCHAR* SequenceName) const;
	void PlayOneShot(UAnimSequence* Sequence);
	UAnimSequence* SelectHitReactSequence(AActor* DamageCauser) const;

	UPROPERTY(EditDefaultsOnly, Category="Animation")
	TObjectPtr<UAnimSequence> IdleSequence;

	UPROPERTY(EditDefaultsOnly, Category="Animation")
	TObjectPtr<UAnimSequence> HitReactFrontSequence;

	UPROPERTY(EditDefaultsOnly, Category="Animation")
	TObjectPtr<UAnimSequence> HitReactBackSequence;

	UPROPERTY(EditDefaultsOnly, Category="Animation")
	TObjectPtr<UAnimSequence> HitReactLeftSequence;

	UPROPERTY(EditDefaultsOnly, Category="Animation")
	TObjectPtr<UAnimSequence> HitReactRightSequence;

	UPROPERTY(EditDefaultsOnly, Category="Animation")
	TObjectPtr<UAnimSequence> DeathSequence;

	float HitReactTimeRemaining = 0.0f;
};
