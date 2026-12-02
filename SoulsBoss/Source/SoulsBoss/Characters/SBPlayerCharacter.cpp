#include "SBPlayerCharacter.h"

#include "Camera/CameraComponent.h"
#include "EnhancedInputComponent.h"
#include "EnhancedInputSubsystems.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/SpringArmComponent.h"
#include "InputAction.h"
#include "InputMappingContext.h"
#include "InputModifiers.h"
#include "Animation/AnimSequence.h"
#include "Components/SkeletalMeshComponent.h"
#include "Engine/LocalPlayer.h"

namespace SBAnimPaths
{
	const TCHAR* GreystoneMesh = TEXT("/Game/ParagonGreystone/Characters/Heroes/Greystone/Meshes/Greystone.Greystone");
	const TCHAR* AnimRoot = TEXT("/Game/ParagonGreystone/Characters/Heroes/Greystone/Animations");
}

static UAnimSequence* LoadGreystoneSequence(const TCHAR* SequenceName)
{
	const FString Path = FString::Printf(TEXT("%s/%s.%s"), SBAnimPaths::AnimRoot, SequenceName, SequenceName);
	return Cast<UAnimSequence>(StaticLoadObject(UAnimSequence::StaticClass(), nullptr, *Path));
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

	IdleSequence = LoadGreystoneSequence(TEXT("Idle"));
	JogForwardSequence = LoadGreystoneSequence(TEXT("Jog_Fwd"));
	JogBackwardSequence = LoadGreystoneSequence(TEXT("Jog_Bwd"));
	JogLeftSequence = LoadGreystoneSequence(TEXT("Jog_Left"));
	JogRightSequence = LoadGreystoneSequence(TEXT("Jog_Right"));
	LightAttackASequence = LoadGreystoneSequence(TEXT("Attack_PrimaryA"));
	LightAttackBSequence = LoadGreystoneSequence(TEXT("Attack_PrimaryB"));
	LightAttackCSequence = LoadGreystoneSequence(TEXT("Attack_PrimaryC"));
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
	if (!WalkAction) WalkAction = CreateBoolInputAction(TEXT("IA_SB_Walk_Runtime"));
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
		EnhancedInput->BindAction(WalkAction, ETriggerEvent::Started, this, &ASBPlayerCharacter::WalkStarted);
		EnhancedInput->BindAction(WalkAction, ETriggerEvent::Completed, this, &ASBPlayerCharacter::WalkCompleted);
	}
}

void ASBPlayerCharacter::BeginPlay()
{
	Super::BeginPlay();
	EnsureAnimationAssets();
	PlayLoopingAnimation(IdleSequence);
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
}

void ASBPlayerCharacter::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	UpdateAttack(DeltaSeconds);
	UpdateLocomotionAnimation();
}

void ASBPlayerCharacter::Move(const FInputActionValue& Value)
{
	const FVector2D MovementVector = Value.Get<FVector2D>();
	if (!Controller) return;

	const FRotator YawRotation(0.0f, Controller->GetControlRotation().Yaw, 0.0f);
	const FVector ForwardDirection = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X);
	const FVector RightDirection = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y);
	AddMovementInput(ForwardDirection, MovementVector.Y);
	AddMovementInput(RightDirection, MovementVector.X);
}

void ASBPlayerCharacter::Look(const FInputActionValue& Value)
{
	const FVector2D LookVector = Value.Get<FVector2D>();
	AddControllerYawInput(LookVector.X);
	AddControllerPitchInput(-LookVector.Y);
}

void ASBPlayerCharacter::WalkStarted(const FInputActionValue& Value)
{
	bWalkHeld = true;
	if (!bAttacking) GetCharacterMovement()->MaxWalkSpeed = 170.0f;
}

void ASBPlayerCharacter::WalkCompleted(const FInputActionValue& Value)
{
	bWalkHeld = false;
	if (!bAttacking) GetCharacterMovement()->MaxWalkSpeed = 420.0f;
}

void ASBPlayerCharacter::LightAttackStarted(const FInputActionValue& Value)
{
	if (!bAttacking)
	{
		StartAttack(0);
	}
	else
	{
		bQueuedAttack = true;
	}
}

void ASBPlayerCharacter::StartAttack(int32 ComboIndex)
{
	EnsureAnimationAssets();
	UAnimSequence* AttackSequence = nullptr;
	switch (ComboIndex)
	{
	case 0: AttackSequence = LightAttackASequence; break;
	case 1: AttackSequence = LightAttackBSequence; break;
	case 2: AttackSequence = LightAttackCSequence; break;
	default: return;
	}
	if (!AttackSequence) return;

	if (Controller)
	{
		const FRotator ControlYaw(0.0f, Controller->GetControlRotation().Yaw, 0.0f);
		SetActorRotation(ControlYaw);
	}

	GetMesh()->SetAnimationMode(EAnimationMode::AnimationSingleNode);
	GetMesh()->PlayAnimation(AttackSequence, false);
	bAttacking = true;
	bQueuedAttack = false;
	CurrentComboIndex = ComboIndex;
	AttackTimeRemaining = AttackSequence->GetPlayLength();
	GetCharacterMovement()->MaxWalkSpeed = 110.0f;
	CurrentLoopSequence = nullptr;
}

void ASBPlayerCharacter::UpdateAttack(float DeltaSeconds)
{
	if (!bAttacking) return;

	AttackTimeRemaining -= DeltaSeconds;
	if (AttackTimeRemaining > 0.0f) return;

	if (bQueuedAttack && CurrentComboIndex < 2)
	{
		StartAttack(CurrentComboIndex + 1);
		return;
	}

	bAttacking = false;
	bQueuedAttack = false;
	CurrentComboIndex = 0;
	GetCharacterMovement()->MaxWalkSpeed = bWalkHeld ? 170.0f : 420.0f;
}

void ASBPlayerCharacter::PlayLoopingAnimation(UAnimSequence* Sequence)
{
	if (!Sequence || CurrentLoopSequence == Sequence || bAttacking) return;
	GetMesh()->SetAnimationMode(EAnimationMode::AnimationSingleNode);
	GetMesh()->PlayAnimation(Sequence, true);
	CurrentLoopSequence = Sequence;
}

UAnimSequence* ASBPlayerCharacter::SelectLocomotionSequence() const
{
	const_cast<ASBPlayerCharacter*>(this)->EnsureAnimationAssets();
	const FVector Velocity = GetVelocity();
	const FVector PlanarVelocity(Velocity.X, Velocity.Y, 0.0f);
	if (PlanarVelocity.SizeSquared2D() < 100.0f) return IdleSequence;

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
	if (bAttacking) return;
	PlayLoopingAnimation(SelectLocomotionSequence());
}
