#include "SBPlayerCharacter.h"

#include "Animation/AnimSequence.h"
#include "Camera/CameraComponent.h"
#include "Combat/SBHealthComponent.h"
#include "Combat/SBStaminaComponent.h"
#include "Combat/SBWeaponTraceComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "EnhancedInputComponent.h"
#include "EnhancedInputSubsystems.h"
#include "Engine/LocalPlayer.h"
#include "EngineUtils.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/Controller.h"
#include "GameFramework/SpringArmComponent.h"
#include "InputAction.h"
#include "InputMappingContext.h"
#include "InputModifiers.h"

namespace SBAnimPaths
{
	const TCHAR* GreystoneMesh = TEXT("/Game/ParagonGreystone/Characters/Heroes/Greystone/Meshes/Greystone.Greystone");
	const TCHAR* AnimRoot = TEXT("/Game/ParagonGreystone/Characters/Heroes/Greystone/Animations");
}

namespace
{
	UAnimSequence* LoadGreystoneSequence(const TCHAR* SequenceName)
	{
		const FString Path = FString::Printf(TEXT("%s/%s.%s"), SBAnimPaths::AnimRoot, SequenceName, SequenceName);
		return Cast<UAnimSequence>(StaticLoadObject(UAnimSequence::StaticClass(), nullptr, *Path));
	}

	struct FSBAttackTiming
	{
		float StaminaCost = 0.0f;
		float Damage = 0.0f;
		float HitStartTime = 0.0f;
		float HitEndTime = 0.0f;
		float CancelTime = 0.0f;
	};

	FSBAttackTiming MakeAttackTiming(const FSBCombatTuning& Tuning, int32 ComboIndex, float Duration)
	{
		FSBAttackTiming Timing;
		float HitStartFraction = Tuning.LightAttackHitStartFractionA;
		float HitEndFraction = Tuning.LightAttackHitEndFractionA;
		float CancelFraction = Tuning.LightAttackCancelFractionA;
		Timing.StaminaCost = Tuning.LightAttackStaminaCostA;
		Timing.Damage = Tuning.LightAttackDamageA;

		if (ComboIndex == 1)
		{
			HitStartFraction = Tuning.LightAttackHitStartFractionB;
			HitEndFraction = Tuning.LightAttackHitEndFractionB;
			CancelFraction = Tuning.LightAttackCancelFractionB;
			Timing.StaminaCost = Tuning.LightAttackStaminaCostB;
			Timing.Damage = Tuning.LightAttackDamageB;
		}
		else if (ComboIndex == 2)
		{
			HitStartFraction = Tuning.LightAttackHitStartFractionC;
			HitEndFraction = Tuning.LightAttackHitEndFractionC;
			CancelFraction = Tuning.LightAttackCancelFractionC;
			Timing.StaminaCost = Tuning.LightAttackStaminaCostC;
			Timing.Damage = Tuning.LightAttackDamageC;
		}

		Timing.HitStartTime = Duration * FMath::Clamp(HitStartFraction, 0.0f, 1.0f);
		Timing.HitEndTime = Duration * FMath::Clamp(HitEndFraction, 0.0f, 1.0f);
		Timing.CancelTime = Duration * FMath::Clamp(CancelFraction, 0.0f, 1.0f);
		Timing.HitEndTime = FMath::Max(Timing.HitEndTime, Timing.HitStartTime);
		Timing.CancelTime = FMath::Max(Timing.CancelTime, Timing.HitEndTime);
		return Timing;
	}
}

ASBPlayerCharacter::ASBPlayerCharacter()
{
	PrimaryActorTick.bCanEverTick = true;
	bUseControllerRotationPitch = false;
	bUseControllerRotationYaw = false;
	bUseControllerRotationRoll = false;

	UCharacterMovementComponent* Movement = GetCharacterMovement();
	Movement->bOrientRotationToMovement = true;
	Movement->RotationRate = FRotator(0.0f, 540.0f, 0.0f);
	Movement->MaxWalkSpeed = 420.0f;
	Movement->BrakingDecelerationWalking = 1200.0f;
	Movement->GroundFriction = 8.0f;

	CameraBoom = CreateDefaultSubobject<USpringArmComponent>(TEXT("CameraBoom"));
	CameraBoom->SetupAttachment(RootComponent);
	CameraBoom->TargetArmLength = 360.0f;
	CameraBoom->SocketOffset = FVector(0.0f, 55.0f, 70.0f);
	CameraBoom->bUsePawnControlRotation = true;
	CameraBoom->bEnableCameraLag = true;
	CameraBoom->CameraLagSpeed = 9.0f;

	FollowCamera = CreateDefaultSubobject<UCameraComponent>(TEXT("FollowCamera"));
	FollowCamera->SetupAttachment(CameraBoom, USpringArmComponent::SocketName);
	FollowCamera->bUsePawnControlRotation = false;

	StaminaComponent = CreateDefaultSubobject<USBStaminaComponent>(TEXT("StaminaComponent"));
	WeaponTraceComponent = CreateDefaultSubobject<USBWeaponTraceComponent>(TEXT("WeaponTraceComponent"));

	if (USkeletalMeshComponent* MeshComponent = GetMesh())
	{
		if (USkeletalMesh* GreystoneMesh = Cast<USkeletalMesh>(StaticLoadObject(USkeletalMesh::StaticClass(), nullptr, SBAnimPaths::GreystoneMesh)))
		{
			MeshComponent->SetSkeletalMeshAsset(GreystoneMesh);
		}
		MeshComponent->SetRelativeLocation(FVector(0.0f, 0.0f, -88.0f));
		MeshComponent->SetRelativeRotation(FRotator(0.0f, -90.0f, 0.0f));
		MeshComponent->SetAnimationMode(EAnimationMode::AnimationSingleNode);
	}
	EnsureAnimationAssets();
}

void ASBPlayerCharacter::BeginPlay()
{
	Super::BeginPlay();
	Tuning = FSBCombatTuning::LoadFromCsv();
	if (HealthComponent)
	{
		HealthComponent->SetMaxHealth(Tuning.MaxHealth, true);
	}
	if (StaminaComponent)
	{
		StaminaComponent->SetMaxStamina(Tuning.MaxStamina, true);
		StaminaComponent->SetRegenerationParameters(Tuning.StaminaRegenPerSecond, Tuning.StaminaRegenDelay);
	}
	HealingCharges = FMath::RoundToInt(Tuning.HealingCharges);
	EnsureAnimationAssets();
	PlayLoopingAnimation(IdleSequence);
}

UInputAction* ASBPlayerCharacter::CreateBoolInputAction(const FName Name) const
{
	UInputAction* Action = NewObject<UInputAction>(const_cast<ASBPlayerCharacter*>(this), Name);
	Action->ValueType = EInputActionValueType::Boolean;
	return Action;
}

UInputAction* ASBPlayerCharacter::CreateAxis2DInputAction(const FName Name) const
{
	UInputAction* Action = NewObject<UInputAction>(const_cast<ASBPlayerCharacter*>(this), Name);
	Action->ValueType = EInputActionValueType::Axis2D;
	return Action;
}

void ASBPlayerCharacter::EnsureRuntimeInputObjects()
{
	if (!MoveAction) MoveAction = CreateAxis2DInputAction(TEXT("IA_SB_Move_Runtime"));
	if (!LookAction) LookAction = CreateAxis2DInputAction(TEXT("IA_SB_Look_Runtime"));
	if (!LightAttackAction) LightAttackAction = CreateBoolInputAction(TEXT("IA_SB_LightAttack_Runtime"));
	if (!DodgeAction) DodgeAction = CreateBoolInputAction(TEXT("IA_SB_Dodge_Runtime"));
	if (!HealAction) HealAction = CreateBoolInputAction(TEXT("IA_SB_Heal_Runtime"));
	if (!LockOnAction) LockOnAction = CreateBoolInputAction(TEXT("IA_SB_LockOn_Runtime"));
	if (!WalkAction) WalkAction = CreateBoolInputAction(TEXT("IA_SB_Walk_Runtime"));
}

void ASBPlayerCharacter::EnsureAnimationAssets()
{
	if (!IdleSequence) IdleSequence = LoadGreystoneSequence(TEXT("Idle"));
	if (!JogForwardSequence) JogForwardSequence = LoadGreystoneSequence(TEXT("Jog_Fwd"));
	if (!JogBackwardSequence) JogBackwardSequence = LoadGreystoneSequence(TEXT("Jog_Bwd"));
	if (!JogLeftSequence) JogLeftSequence = LoadGreystoneSequence(TEXT("Jog_Left"));
	if (!JogRightSequence) JogRightSequence = LoadGreystoneSequence(TEXT("Jog_Right"));
	if (!LightAttackASequence) LightAttackASequence = LoadGreystoneSequence(TEXT("Attack_PrimaryA"));
	if (!LightAttackBSequence) LightAttackBSequence = LoadGreystoneSequence(TEXT("Attack_PrimaryB"));
	if (!LightAttackCSequence) LightAttackCSequence = LoadGreystoneSequence(TEXT("Attack_PrimaryC"));
	if (!CastSequence) CastSequence = LoadGreystoneSequence(TEXT("Cast"));
	if (!HitReactFrontSequence) HitReactFrontSequence = LoadGreystoneSequence(TEXT("HitReact_Front"));
	if (!HitReactBackSequence) HitReactBackSequence = LoadGreystoneSequence(TEXT("HitReact_Back"));
	if (!HitReactLeftSequence) HitReactLeftSequence = LoadGreystoneSequence(TEXT("HitReact_Left"));
	if (!HitReactRightSequence) HitReactRightSequence = LoadGreystoneSequence(TEXT("HitReact_Right"));
	if (!DeathSequence) DeathSequence = LoadGreystoneSequence(TEXT("Death"));
}

void ASBPlayerCharacter::AddMovementKeyMapping(UInputMappingContext* Context, const FKey Key, bool bSwizzle, bool bNegate) const
{
	FEnhancedActionKeyMapping& Mapping = Context->MapKey(MoveAction, Key);
	if (bSwizzle)
	{
		UInputModifierSwizzleAxis* Swizzle = NewObject<UInputModifierSwizzleAxis>(Context);
		Swizzle->Order = EInputAxisSwizzle::YXZ;
		Mapping.Modifiers.Add(Swizzle);
	}
	if (bNegate)
	{
		UInputModifierNegate* Negate = NewObject<UInputModifierNegate>(Context);
		Negate->bX = true;
		Negate->bY = true;
		Negate->bZ = true;
		Mapping.Modifiers.Add(Negate);
	}
}

void ASBPlayerCharacter::SetupPlayerInputComponent(UInputComponent* PlayerInputComponent)
{
	Super::SetupPlayerInputComponent(PlayerInputComponent);
	EnsureRuntimeInputObjects();

	if (APlayerController* PlayerController = Cast<APlayerController>(GetController()))
	{
		if (UEnhancedInputLocalPlayerSubsystem* Subsystem = ULocalPlayer::GetSubsystem<UEnhancedInputLocalPlayerSubsystem>(PlayerController->GetLocalPlayer()))
		{
			UInputMappingContext* Context = NewObject<UInputMappingContext>(this, TEXT("IMC_SB_Runtime"));
			AddMovementKeyMapping(Context, EKeys::W, true, false);
			AddMovementKeyMapping(Context, EKeys::S, true, true);
			AddMovementKeyMapping(Context, EKeys::D, false, false);
			AddMovementKeyMapping(Context, EKeys::A, false, true);
			Context->MapKey(LookAction, EKeys::Mouse2D);
			Context->MapKey(LightAttackAction, EKeys::LeftMouseButton);
			Context->MapKey(DodgeAction, EKeys::SpaceBar);
			Context->MapKey(HealAction, EKeys::R);
			Context->MapKey(LockOnAction, EKeys::Tab);
			Context->MapKey(LockOnAction, EKeys::MiddleMouseButton);
			Context->MapKey(WalkAction, EKeys::LeftShift);
			Subsystem->AddMappingContext(Context, 0);

			FInputModeGameOnly InputMode;
			PlayerController->SetInputMode(InputMode);
			PlayerController->bShowMouseCursor = false;
		}
	}

	if (UEnhancedInputComponent* EnhancedInput = Cast<UEnhancedInputComponent>(PlayerInputComponent))
	{
		EnhancedInput->BindAction(MoveAction, ETriggerEvent::Triggered, this, &ASBPlayerCharacter::Move);
		EnhancedInput->BindAction(LookAction, ETriggerEvent::Triggered, this, &ASBPlayerCharacter::Look);
		EnhancedInput->BindAction(LightAttackAction, ETriggerEvent::Started, this, &ASBPlayerCharacter::LightAttackStarted);
		EnhancedInput->BindAction(DodgeAction, ETriggerEvent::Started, this, &ASBPlayerCharacter::DodgeStarted);
		EnhancedInput->BindAction(HealAction, ETriggerEvent::Started, this, &ASBPlayerCharacter::HealStarted);
		EnhancedInput->BindAction(LockOnAction, ETriggerEvent::Started, this, &ASBPlayerCharacter::LockOnStarted);
		EnhancedInput->BindAction(WalkAction, ETriggerEvent::Started, this, &ASBPlayerCharacter::WalkStarted);
		EnhancedInput->BindAction(WalkAction, ETriggerEvent::Completed, this, &ASBPlayerCharacter::WalkCompleted);
	}
}

void ASBPlayerCharacter::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	UpdateBufferedInput(DeltaSeconds);
	UpdateAttack(DeltaSeconds);
	UpdateDodge(DeltaSeconds);
	UpdateHealing(DeltaSeconds);
	UpdateHitStun(DeltaSeconds);
	TryConsumeBufferedAction();
	UpdateLockOn(DeltaSeconds);
	UpdateLocomotionAnimation();
}

void ASBPlayerCharacter::Move(const FInputActionValue& Value)
{
	const FVector2D MovementVector = Value.Get<FVector2D>();
	if (!Controller)
	{
		return;
	}
	if (!MovementVector.IsNearlyZero())
	{
		LastMoveInput = MovementVector;
	}
	if (ActionState == ESBPlayerActionState::Dodging || ActionState == ESBPlayerActionState::Healing || ActionState == ESBPlayerActionState::HitStun || ActionState == ESBPlayerActionState::Dead)
	{
		return;
	}

	const FRotator YawRotation(0.0f, Controller->GetControlRotation().Yaw, 0.0f);
	const FVector ForwardDirection = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X);
	const FVector RightDirection = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y);
	AddMovementInput(ForwardDirection, MovementVector.Y);
	AddMovementInput(RightDirection, MovementVector.X);
}

void ASBPlayerCharacter::MoveCompleted(const FInputActionValue& Value)
{
	LastMoveInput = FVector2D::ZeroVector;
}

void ASBPlayerCharacter::Look(const FInputActionValue& Value)
{
	if (LockOnTarget)
	{
		return;
	}
	const FVector2D LookVector = Value.Get<FVector2D>();
	AddControllerYawInput(LookVector.X);
	AddControllerPitchInput(-LookVector.Y);
}

void ASBPlayerCharacter::WalkStarted(const FInputActionValue& Value)
{
	bWalkHeld = true;
	ApplyLocomotionSpeed();
}

void ASBPlayerCharacter::WalkCompleted(const FInputActionValue& Value)
{
	bWalkHeld = false;
	ApplyLocomotionSpeed();
}

void ASBPlayerCharacter::LightAttackStarted(const FInputActionValue& Value)
{
	if (ActionState == ESBPlayerActionState::Dead)
	{
		return;
	}
	if (ActionState == ESBPlayerActionState::Free)
	{
		StartAttack(0);
		return;
	}
	if (ActionState == ESBPlayerActionState::Attacking)
	{
		if (CanCancelCurrentAttack() && CurrentComboIndex < 2)
		{
			StartAttack(CurrentComboIndex + 1);
		}
		else
		{
			bQueuedAttack = true;
			BufferInput(ESBBufferedAction::LightAttack);
		}
		return;
	}
	BufferInput(ESBBufferedAction::LightAttack);
}

void ASBPlayerCharacter::DodgeStarted(const FInputActionValue& Value)
{
	if (ActionState == ESBPlayerActionState::Dead)
	{
		return;
	}
	if (!TryStartDodge())
	{
		BufferInput(ESBBufferedAction::Dodge);
	}
}

void ASBPlayerCharacter::HealStarted(const FInputActionValue& Value)
{
	if (ActionState == ESBPlayerActionState::Dead)
	{
		return;
	}
	if (!TryStartHealing())
	{
		BufferInput(ESBBufferedAction::Heal);
	}
}

void ASBPlayerCharacter::LockOnStarted(const FInputActionValue& Value)
{
	if (ActionState != ESBPlayerActionState::Dead)
	{
		ToggleLockOn();
	}
}

bool ASBPlayerCharacter::StartAttack(int32 ComboIndex)
{
	EnsureAnimationAssets();
	UAnimSequence* AttackSequence = nullptr;
	switch (ComboIndex)
	{
	case 0: AttackSequence = LightAttackASequence; break;
	case 1: AttackSequence = LightAttackBSequence; break;
	case 2: AttackSequence = LightAttackCSequence; break;
	default: return false;
	}
	if (!AttackSequence || !StaminaComponent)
	{
		return false;
	}
	if (ActionState != ESBPlayerActionState::Free && !CanCancelCurrentAttack())
	{
		return false;
	}

	AttackDuration = AttackSequence->GetPlayLength();
	const FSBAttackTiming Timing = MakeAttackTiming(Tuning, ComboIndex, AttackDuration);
	if (!StaminaComponent->TryConsume(Timing.StaminaCost))
	{
		return false;
	}

	if (LockOnTarget)
	{
		const FVector ToTarget = (LockOnTarget->GetActorLocation() - GetActorLocation()).GetSafeNormal2D();
		if (!ToTarget.IsNearlyZero())
		{
			SetActorRotation(ToTarget.Rotation());
		}
	}
	else if (Controller)
	{
		const FRotator ControlYaw(0.0f, Controller->GetControlRotation().Yaw, 0.0f);
		SetActorRotation(ControlYaw);
	}

	ActionState = ESBPlayerActionState::Attacking;
	AttackElapsed = 0.0f;
	AttackHitStartTime = Timing.HitStartTime;
	AttackHitEndTime = Timing.HitEndTime;
	AttackCancelTime = Timing.CancelTime;
	CurrentAttackDamage = Timing.Damage;
	CurrentComboIndex = ComboIndex;
	bQueuedAttack = false;
	if (BufferedAction == ESBBufferedAction::LightAttack)
	{
		ClearBufferedInput();
	}
	CurrentLoopSequence = nullptr;
	if (WeaponTraceComponent)
	{
		WeaponTraceComponent->ResetSwing();
	}
	GetCharacterMovement()->MaxWalkSpeed = 110.0f;
	PlayOneShotSequence(AttackSequence);
	UpdateMovementOrientationMode();
	return true;
}

void ASBPlayerCharacter::UpdateAttack(float DeltaSeconds)
{
	if (ActionState != ESBPlayerActionState::Attacking)
	{
		return;
	}

	AttackElapsed += DeltaSeconds;
	if (WeaponTraceComponent && AttackElapsed >= AttackHitStartTime && AttackElapsed <= AttackHitEndTime)
	{
		WeaponTraceComponent->SweepForHits(this, CurrentAttackDamage);
	}

	if (AttackElapsed >= AttackCancelTime && bQueuedAttack && CurrentComboIndex < 2)
	{
		if (StartAttack(CurrentComboIndex + 1))
		{
			return;
		}
		bQueuedAttack = false;
	}

	if (AttackElapsed >= AttackDuration)
	{
		FinishActionToFree();
	}
}

bool ASBPlayerCharacter::CanCancelCurrentAttack() const
{
	return ActionState == ESBPlayerActionState::Attacking && AttackElapsed >= AttackCancelTime;
}

bool ASBPlayerCharacter::TryStartDodge()
{
	if (!(ActionState == ESBPlayerActionState::Free || CanCancelCurrentAttack()) || !StaminaComponent)
	{
		return false;
	}
	if (!StaminaComponent->TryConsume(Tuning.DodgeStaminaCost))
	{
		return false;
	}

	DodgeDirection = GetDesiredDodgeDirection();
	if (DodgeDirection.IsNearlyZero())
	{
		DodgeDirection = GetActorForwardVector();
	}
	DodgeDirection.Z = 0.0f;
	DodgeDirection.Normalize();

	ActionState = ESBPlayerActionState::Dodging;
	DodgeElapsed = 0.0f;
	bQueuedAttack = false;
	CurrentLoopSequence = nullptr;
	GetCharacterMovement()->StopMovementImmediately();
	GetCharacterMovement()->MaxWalkSpeed = 0.0f;
	SetActorRotation(DodgeDirection.Rotation());
	PlayOneShotSequence(SelectDodgeSequence(DodgeDirection), 1.2f);
	UpdateMovementOrientationMode();
	return true;
}

void ASBPlayerCharacter::UpdateDodge(float DeltaSeconds)
{
	if (ActionState != ESBPlayerActionState::Dodging)
	{
		return;
	}
	DodgeElapsed += DeltaSeconds;
	const float DodgeSpeed = Tuning.DodgeDistanceCm / FMath::Max(0.01f, Tuning.DodgeDurationSeconds);
	FHitResult SweepHit;
	AddActorWorldOffset(DodgeDirection * DodgeSpeed * DeltaSeconds, true, &SweepHit);
	if (DodgeElapsed >= Tuning.DodgeDurationSeconds)
	{
		FinishActionToFree();
	}
}

bool ASBPlayerCharacter::IsInvulnerable() const
{
	if (ActionState == ESBPlayerActionState::Dead)
	{
		return true;
	}
	return ActionState == ESBPlayerActionState::Dodging && DodgeElapsed >= Tuning.DodgeIFramesStartSeconds && DodgeElapsed <= Tuning.DodgeIFramesEndSeconds;
}

bool ASBPlayerCharacter::TryStartHealing()
{
	if (!(ActionState == ESBPlayerActionState::Free || CanCancelCurrentAttack()))
	{
		return false;
	}
	if (HealingCharges <= 0 || !HealthComponent || HealthComponent->GetCurrentHealth() >= HealthComponent->GetMaxHealth())
	{
		return false;
	}

	HealingCharges = FMath::Max(0, HealingCharges - 1);
	ActionState = ESBPlayerActionState::Healing;
	HealingElapsed = 0.0f;
	HealingDuration = CastSequence ? CastSequence->GetPlayLength() : Tuning.HealingDurationSeconds;
	bHealingApplied = false;
	bQueuedAttack = false;
	CurrentLoopSequence = nullptr;
	GetCharacterMovement()->StopMovementImmediately();
	GetCharacterMovement()->MaxWalkSpeed = 0.0f;
	PlayOneShotSequence(CastSequence);
	UpdateMovementOrientationMode();
	return true;
}

void ASBPlayerCharacter::UpdateHealing(float DeltaSeconds)
{
	if (ActionState != ESBPlayerActionState::Healing)
	{
		return;
	}
	HealingElapsed += DeltaSeconds;
	if (!bHealingApplied && HealingElapsed >= Tuning.HealingApplyTimeSeconds)
	{
		bHealingApplied = true;
		if (HealthComponent)
		{
			HealthComponent->Heal(Tuning.HealingAmount);
		}
	}
	if (HealingElapsed >= HealingDuration)
	{
		FinishActionToFree();
	}
}

void ASBPlayerCharacter::HandleHitReaction(float DamageAmount, AActor* DamageCauser)
{
	if (IsDead())
	{
		return;
	}
	ActionState = ESBPlayerActionState::HitStun;
	HitStunTimeRemaining = Tuning.HitStunSeconds;
	bQueuedAttack = false;
	CurrentLoopSequence = nullptr;
	if (WeaponTraceComponent)
	{
		WeaponTraceComponent->ResetSwing();
	}
	GetCharacterMovement()->StopMovementImmediately();
	GetCharacterMovement()->MaxWalkSpeed = 0.0f;
	PlayOneShotSequence(SelectHitReactSequence(DamageCauser));
	UpdateMovementOrientationMode();
}

void ASBPlayerCharacter::UpdateHitStun(float DeltaSeconds)
{
	if (ActionState != ESBPlayerActionState::HitStun)
	{
		return;
	}
	HitStunTimeRemaining -= DeltaSeconds;
	if (HitStunTimeRemaining <= 0.0f)
	{
		FinishActionToFree();
	}
}

void ASBPlayerCharacter::HandleDeath()
{
	Super::HandleDeath();
	ActionState = ESBPlayerActionState::Dead;
	LockOnTarget = nullptr;
	ClearBufferedInput();
	bQueuedAttack = false;
	CurrentLoopSequence = nullptr;
	PlayOneShotSequence(DeathSequence);
}

void ASBPlayerCharacter::BufferInput(ESBBufferedAction Action)
{
	BufferedAction = Action;
	BufferedActionTimeRemaining = Tuning.InputBufferSeconds;
}

void ASBPlayerCharacter::ClearBufferedInput()
{
	BufferedAction = ESBBufferedAction::None;
	BufferedActionTimeRemaining = 0.0f;
}

void ASBPlayerCharacter::UpdateBufferedInput(float DeltaSeconds)
{
	if (BufferedAction == ESBBufferedAction::None)
	{
		return;
	}
	BufferedActionTimeRemaining -= DeltaSeconds;
	if (BufferedActionTimeRemaining <= 0.0f)
	{
		ClearBufferedInput();
	}
}

bool ASBPlayerCharacter::TryConsumeBufferedAction()
{
	if (BufferedAction == ESBBufferedAction::None)
	{
		return false;
	}

	bool bConsumed = false;
	switch (BufferedAction)
	{
	case ESBBufferedAction::LightAttack:
		if (ActionState == ESBPlayerActionState::Free)
		{
			bConsumed = StartAttack(0);
		}
		else if (CanCancelCurrentAttack() && CurrentComboIndex < 2)
		{
			bConsumed = StartAttack(CurrentComboIndex + 1);
		}
		break;
	case ESBBufferedAction::Dodge:
		bConsumed = TryStartDodge();
		break;
	case ESBBufferedAction::Heal:
		bConsumed = TryStartHealing();
		break;
	default:
		break;
	}

	if (bConsumed)
	{
		ClearBufferedInput();
	}
	return bConsumed;
}

void ASBPlayerCharacter::FinishActionToFree()
{
	if (ActionState == ESBPlayerActionState::Dead)
	{
		return;
	}
	ActionState = ESBPlayerActionState::Free;
	AttackElapsed = 0.0f;
	DodgeElapsed = 0.0f;
	HealingElapsed = 0.0f;
	HitStunTimeRemaining = 0.0f;
	CurrentLoopSequence = nullptr;
	GetMesh()->SetPlayRate(1.0f);
	ApplyLocomotionSpeed();
	UpdateMovementOrientationMode();
}

void ASBPlayerCharacter::ApplyLocomotionSpeed()
{
	if (!GetCharacterMovement())
	{
		return;
	}
	if (ActionState == ESBPlayerActionState::Free)
	{
		GetCharacterMovement()->MaxWalkSpeed = bWalkHeld ? 170.0f : 420.0f;
	}
}

void ASBPlayerCharacter::UpdateMovementOrientationMode()
{
	if (UCharacterMovementComponent* Movement = GetCharacterMovement())
	{
		Movement->bOrientRotationToMovement = ActionState == ESBPlayerActionState::Free && !LockOnTarget;
	}
}

void ASBPlayerCharacter::ToggleLockOn()
{
	if (LockOnTarget)
	{
		LockOnTarget = nullptr;
		UpdateMovementOrientationMode();
		return;
	}
	LockOnTarget = FindLockOnTarget();
	UpdateMovementOrientationMode();
}

ASBCharacterBase* ASBPlayerCharacter::FindLockOnTarget() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}

	ASBCharacterBase* BestTarget = nullptr;
	float BestDistanceSquared = FMath::Square(Tuning.LockOnRangeCm);
	for (TActorIterator<ASBCharacterBase> It(World); It; ++It)
	{
		ASBCharacterBase* Candidate = *It;
		if (!Candidate || Candidate == this || Candidate->IsDead())
		{
			continue;
		}
		const float DistanceSquared = FVector::DistSquared2D(Candidate->GetActorLocation(), GetActorLocation());
		if (DistanceSquared < BestDistanceSquared)
		{
			BestDistanceSquared = DistanceSquared;
			BestTarget = Candidate;
		}
	}
	return BestTarget;
}

void ASBPlayerCharacter::UpdateLockOn(float DeltaSeconds)
{
	if (!LockOnTarget)
	{
		return;
	}
	if (LockOnTarget->IsDead() || FVector::Dist2D(LockOnTarget->GetActorLocation(), GetActorLocation()) > Tuning.LockOnBreakRangeCm)
	{
		LockOnTarget = nullptr;
		UpdateMovementOrientationMode();
		return;
	}

	const FVector ToTarget = (LockOnTarget->GetActorLocation() - GetActorLocation()).GetSafeNormal2D();
	if (ToTarget.IsNearlyZero())
	{
		return;
	}
	const float DesiredYaw = ToTarget.Rotation().Yaw;
	if (Controller)
	{
		const FRotator CurrentRotation = Controller->GetControlRotation();
		const FRotator DesiredRotation(CurrentRotation.Pitch, DesiredYaw, 0.0f);
		const FRotator NewRotation = FMath::RInterpConstantTo(CurrentRotation, DesiredRotation, DeltaSeconds, 720.0f);
		Controller->SetControlRotation(NewRotation);
	}
	if (!GetCharacterMovement()->bOrientRotationToMovement)
	{
		const FRotator NewActorRotation = FMath::RInterpConstantTo(GetActorRotation(), FRotator(0.0f, DesiredYaw, 0.0f), DeltaSeconds, 720.0f);
		SetActorRotation(NewActorRotation);
	}
}

FVector ASBPlayerCharacter::GetDesiredDodgeDirection() const
{
	if (!LastMoveInput.IsNearlyZero() && Controller)
	{
		const FRotator YawRotation(0.0f, Controller->GetControlRotation().Yaw, 0.0f);
		const FVector ForwardDirection = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X);
		const FVector RightDirection = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y);
		return (ForwardDirection * LastMoveInput.Y + RightDirection * LastMoveInput.X).GetSafeNormal2D();
	}
	const FVector VelocityDirection = GetVelocity().GetSafeNormal2D();
	if (!VelocityDirection.IsNearlyZero())
	{
		return VelocityDirection;
	}
	return GetActorForwardVector();
}

UAnimSequence* ASBPlayerCharacter::SelectDodgeSequence(const FVector& WorldDirection) const
{
	const FVector Direction = WorldDirection.GetSafeNormal2D();
	const float ForwardAmount = FVector::DotProduct(Direction, GetActorForwardVector());
	const float RightAmount = FVector::DotProduct(Direction, GetActorRightVector());
	if (FMath::Abs(ForwardAmount) >= FMath::Abs(RightAmount))
	{
		return ForwardAmount >= 0.0f ? JogForwardSequence : JogBackwardSequence;
	}
	return RightAmount >= 0.0f ? JogRightSequence : JogLeftSequence;
}

UAnimSequence* ASBPlayerCharacter::SelectHitReactSequence(AActor* DamageCauser) const
{
	if (!DamageCauser)
	{
		return HitReactFrontSequence;
	}
	const FVector ToCauser = (DamageCauser->GetActorLocation() - GetActorLocation()).GetSafeNormal2D();
	const float ForwardAmount = FVector::DotProduct(ToCauser, GetActorForwardVector());
	const float RightAmount = FVector::DotProduct(ToCauser, GetActorRightVector());
	if (FMath::Abs(ForwardAmount) >= FMath::Abs(RightAmount))
	{
		return ForwardAmount >= 0.0f ? HitReactFrontSequence : HitReactBackSequence;
	}
	return RightAmount >= 0.0f ? HitReactRightSequence : HitReactLeftSequence;
}

void ASBPlayerCharacter::PlayLoopingAnimation(UAnimSequence* Sequence)
{
	if (!Sequence || CurrentLoopSequence == Sequence || ActionState != ESBPlayerActionState::Free)
	{
		return;
	}
	GetMesh()->SetAnimationMode(EAnimationMode::AnimationSingleNode);
	GetMesh()->SetPlayRate(1.0f);
	GetMesh()->PlayAnimation(Sequence, true);
	CurrentLoopSequence = Sequence;
}

void ASBPlayerCharacter::PlayOneShotSequence(UAnimSequence* Sequence, float PlayRate)
{
	if (!Sequence)
	{
		return;
	}
	GetMesh()->SetAnimationMode(EAnimationMode::AnimationSingleNode);
	GetMesh()->SetPlayRate(FMath::Clamp(PlayRate, 0.85f, 1.2f));
	GetMesh()->PlayAnimation(Sequence, false);
}

UAnimSequence* ASBPlayerCharacter::SelectLocomotionSequence() const
{
	const_cast<ASBPlayerCharacter*>(this)->EnsureAnimationAssets();
	const FVector Velocity = GetVelocity();
	const FVector PlanarVelocity(Velocity.X, Velocity.Y, 0.0f);
	if (PlanarVelocity.SizeSquared2D() < 100.0f)
	{
		return IdleSequence;
	}

	const FVector Forward = GetActorForwardVector();
	const FVector Right = GetActorRightVector();
	const FVector Direction = PlanarVelocity.GetSafeNormal2D();
	const float ForwardAmount = FVector::DotProduct(Direction, Forward);
	const float RightAmount = FVector::DotProduct(Direction, Right);
	if (FMath::Abs(ForwardAmount) >= FMath::Abs(RightAmount))
	{
		return ForwardAmount >= 0.0f ? JogForwardSequence : JogBackwardSequence;
	}
	return RightAmount >= 0.0f ? JogRightSequence : JogLeftSequence;
}

void ASBPlayerCharacter::UpdateLocomotionAnimation()
{
	if (ActionState != ESBPlayerActionState::Free)
	{
		return;
	}
	PlayLoopingAnimation(SelectLocomotionSequence());
}
