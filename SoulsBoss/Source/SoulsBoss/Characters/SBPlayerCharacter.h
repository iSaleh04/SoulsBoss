#pragma once

#include "CoreMinimal.h"
#include "Characters/SBCharacterBase.h"
#include "InputActionValue.h"
#include "Combat/SBCombatTuning.h"
#include "SBPlayerCharacter.generated.h"

class UCameraComponent;
class UInputAction;
class UInputMappingContext;
class USpringArmComponent;
class UAnimSequence;
class USBStaminaComponent;
class USBWeaponTraceComponent;

UENUM(BlueprintType)
enum class ESBPlayerActionState : uint8
{
	Free,
	Attacking,
	Dodging,
	Healing,
	HitStun,
	Dead
};

UENUM(BlueprintType)
enum class ESBBufferedAction : uint8
{
	None,
	LightAttack,
	Dodge,
	Heal
};

UCLASS()
class SOULSBOSS_API ASBPlayerCharacter : public ASBCharacterBase
{
	GENERATED_BODY()

public:
	ASBPlayerCharacter();

	virtual void BeginPlay() override;
	virtual void Tick(float DeltaSeconds) override;
	virtual void SetupPlayerInputComponent(UInputComponent* PlayerInputComponent) override;
	virtual bool IsInvulnerable() const override;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category="SoulsBoss|Combat")
	ESBPlayerActionState GetActionState() const { return ActionState; }

	UFUNCTION(BlueprintCallable, BlueprintPure, Category="SoulsBoss|Combat")
	int32 GetHealingCharges() const { return HealingCharges; }

	UFUNCTION(BlueprintCallable, BlueprintPure, Category="SoulsBoss|Combat")
	ASBCharacterBase* GetLockOnTarget() const { return LockOnTarget; }

protected:
	void Move(const FInputActionValue& Value);
	void MoveCompleted(const FInputActionValue& Value);
	void Look(const FInputActionValue& Value);
	void LightAttackStarted(const FInputActionValue& Value);
	void DodgeStarted(const FInputActionValue& Value);
	void HealStarted(const FInputActionValue& Value);
	void LockOnStarted(const FInputActionValue& Value);
	void WalkStarted(const FInputActionValue& Value);
	void WalkCompleted(const FInputActionValue& Value);

	virtual void HandleDeath() override;
	virtual void HandleHitReaction(float DamageAmount, AActor* DamageCauser) override;

	bool StartAttack(int32 ComboIndex);
	void UpdateAttack(float DeltaSeconds);
	void UpdateDodge(float DeltaSeconds);
	void UpdateHealing(float DeltaSeconds);
	void UpdateHitStun(float DeltaSeconds);
	void UpdateLocomotionAnimation();
	void UpdateBufferedInput(float DeltaSeconds);
	void UpdateLockOn(float DeltaSeconds);
	void PlayLoopingAnimation(UAnimSequence* Sequence);
	void PlayOneShotSequence(UAnimSequence* Sequence, float PlayRate = 1.0f);

	bool TryStartDodge();
	bool TryStartHealing();
	bool CanCancelCurrentAttack() const;
	bool TryConsumeBufferedAction();
	void BufferInput(ESBBufferedAction Action);
	void ClearBufferedInput();
	void FinishActionToFree();
	void ApplyLocomotionSpeed();
	void UpdateMovementOrientationMode();
	void ToggleLockOn();
	ASBCharacterBase* FindLockOnTarget() const;
	FVector GetDesiredDodgeDirection() const;
	UAnimSequence* SelectDodgeSequence(const FVector& WorldDirection) const;
	UAnimSequence* SelectHitReactSequence(AActor* DamageCauser) const;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Camera")
	TObjectPtr<USpringArmComponent> CameraBoom;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Camera")
	TObjectPtr<UCameraComponent> FollowCamera;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="SoulsBoss|Combat")
	TObjectPtr<USBStaminaComponent> StaminaComponent;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="SoulsBoss|Combat")
	TObjectPtr<USBWeaponTraceComponent> WeaponTraceComponent;

	UPROPERTY(EditDefaultsOnly, Category="Input")
	TObjectPtr<UInputAction> MoveAction;

	UPROPERTY(EditDefaultsOnly, Category="Input")
	TObjectPtr<UInputAction> LookAction;

	UPROPERTY(EditDefaultsOnly, Category="Input")
	TObjectPtr<UInputAction> LightAttackAction;

	UPROPERTY(EditDefaultsOnly, Category="Input")
	TObjectPtr<UInputAction> DodgeAction;

	UPROPERTY(EditDefaultsOnly, Category="Input")
	TObjectPtr<UInputAction> HealAction;

	UPROPERTY(EditDefaultsOnly, Category="Input")
	TObjectPtr<UInputAction> LockOnAction;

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

	UPROPERTY(EditDefaultsOnly, Category="Animation")
	TObjectPtr<UAnimSequence> CastSequence;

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

private:
	UInputAction* CreateBoolInputAction(const FName Name) const;
	UInputAction* CreateAxis2DInputAction(const FName Name) const;
	void EnsureRuntimeInputObjects();
	void EnsureAnimationAssets();
	void AddMovementKeyMapping(UInputMappingContext* Context, const FKey Key, bool bSwizzle, bool bNegate) const;
	UAnimSequence* SelectLocomotionSequence() const;

	FSBCombatTuning Tuning;
	ESBPlayerActionState ActionState = ESBPlayerActionState::Free;
	ESBBufferedAction BufferedAction = ESBBufferedAction::None;
	float BufferedActionTimeRemaining = 0.0f;

	bool bWalkHeld = false;
	bool bQueuedAttack = false;
	int32 CurrentComboIndex = 0;
	float AttackElapsed = 0.0f;
	float AttackDuration = 0.0f;
	float AttackHitStartTime = 0.0f;
	float AttackHitEndTime = 0.0f;
	float AttackCancelTime = 0.0f;
	float CurrentAttackDamage = 0.0f;
	UAnimSequence* CurrentLoopSequence = nullptr;

	float DodgeElapsed = 0.0f;
	FVector DodgeDirection = FVector::ForwardVector;
	FVector2D LastMoveInput = FVector2D::ZeroVector;

	float HealingElapsed = 0.0f;
	float HealingDuration = 0.0f;
	bool bHealingApplied = false;
	int32 HealingCharges = 3;

	float HitStunTimeRemaining = 0.0f;

	UPROPERTY(Transient)
	TObjectPtr<ASBCharacterBase> LockOnTarget = nullptr;
};
