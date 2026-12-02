#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Character.h"
#include "InputActionValue.h"
#include "SBPlayerCharacter.generated.h"

class UCameraComponent;
class UInputAction;
class UInputMappingContext;
class USpringArmComponent;
class UAnimSequence;

UCLASS()
class SOULSBOSS_API ASBPlayerCharacter : public ACharacter
{
	GENERATED_BODY()

public:
	ASBPlayerCharacter();

	virtual void BeginPlay() override;
	virtual void Tick(float DeltaSeconds) override;
	virtual void SetupPlayerInputComponent(UInputComponent* PlayerInputComponent) override;

protected:
	void Move(const FInputActionValue& Value);
	void Look(const FInputActionValue& Value);
	void LightAttackStarted(const FInputActionValue& Value);
	void WalkStarted(const FInputActionValue& Value);
	void WalkCompleted(const FInputActionValue& Value);

	void StartAttack(int32 ComboIndex);
	void UpdateAttack(float DeltaSeconds);
	void UpdateLocomotionAnimation();
	void PlayLoopingAnimation(UAnimSequence* Sequence);

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Camera")
	TObjectPtr<USpringArmComponent> CameraBoom;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Camera")
	TObjectPtr<UCameraComponent> FollowCamera;

	UPROPERTY(EditDefaultsOnly, Category="Input")
	TObjectPtr<UInputAction> MoveAction;

	UPROPERTY(EditDefaultsOnly, Category="Input")
	TObjectPtr<UInputAction> LookAction;

	UPROPERTY(EditDefaultsOnly, Category="Input")
	TObjectPtr<UInputAction> LightAttackAction;

	UPROPERTY(EditDefaultsOnly, Category="Input")
	TObjectPtr<UInputAction> WalkAction;

	UPROPERTY(EditDefaultsOnly, Category="Animation")
	TObjectPtr<UAnimSequence> IdleSequence;

	UPROPERTY(EditDefaultsOnly, Category="Animation")
	TObjectPtr<UAnimSequence> JogForwardSequence;

	UPROPERTY(EditDefaultsOnly, Category="Animation")
	TObjectPtr<UAnimSequence> JogBackwardSequence;

	UPROPERTY(EditDefaultsOnly, Category="Animation")
	TObjectPtr<UAnimSequence> JogLeftSequence;

	UPROPERTY(EditDefaultsOnly, Category="Animation")
	TObjectPtr<UAnimSequence> JogRightSequence;

	UPROPERTY(EditDefaultsOnly, Category="Animation")
	TObjectPtr<UAnimSequence> LightAttackASequence;

	UPROPERTY(EditDefaultsOnly, Category="Animation")
	TObjectPtr<UAnimSequence> LightAttackBSequence;

	UPROPERTY(EditDefaultsOnly, Category="Animation")
	TObjectPtr<UAnimSequence> LightAttackCSequence;

private:
	UInputAction* CreateBoolInputAction(const FName Name) const;
	UInputAction* CreateAxis2DInputAction(const FName Name) const;
	void EnsureRuntimeInputObjects();
	void EnsureAnimationAssets();
	void AddMovementKeyMapping(UInputMappingContext* Context, const FKey Key, bool bSwizzle, bool bNegate) const;
	UAnimSequence* SelectLocomotionSequence() const;

	bool bWalkHeld = false;
	bool bAttacking = false;
	bool bQueuedAttack = false;
	int32 CurrentComboIndex = 0;
	float AttackTimeRemaining = 0.0f;
	UAnimSequence* CurrentLoopSequence = nullptr;
};
