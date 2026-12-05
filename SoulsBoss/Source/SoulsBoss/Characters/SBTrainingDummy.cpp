#include "SBTrainingDummy.h"

#include "Animation/AnimSequence.h"
#include "Combat/SBCombatTuning.h"
#include "Combat/SBHealthComponent.h"
#include "Components/CapsuleComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "GameFramework/CharacterMovementComponent.h"

namespace
{
	const TCHAR* DummyMeshPath = TEXT("/Game/ParagonGreystone/Characters/Heroes/Greystone/Meshes/Greystone.Greystone");
	const TCHAR* DummyAnimRoot = TEXT("/Game/ParagonGreystone/Characters/Heroes/Greystone/Animations");
}

ASBTrainingDummy::ASBTrainingDummy()
{
	PrimaryActorTick.bCanEverTick = true;

	GetCapsuleComponent()->InitCapsuleSize(65.0f, 130.0f);
	GetCapsuleComponent()->SetCollisionProfileName(TEXT("Pawn"));

	if (UCharacterMovementComponent* Movement = GetCharacterMovement())
	{
		Movement->MaxWalkSpeed = 0.0f;
		Movement->DisableMovement();
	}

	if (USkeletalMeshComponent* MeshComponent = GetMesh())
	{
		if (USkeletalMesh* MeshAsset = Cast<USkeletalMesh>(StaticLoadObject(USkeletalMesh::StaticClass(), nullptr, DummyMeshPath)))
		{
			MeshComponent->SetSkeletalMeshAsset(MeshAsset);
		}
		MeshComponent->SetRelativeLocation(FVector(0.0f, 0.0f, -130.0f));
		MeshComponent->SetRelativeRotation(FRotator(0.0f, -90.0f, 0.0f));
		MeshComponent->SetAnimationMode(EAnimationMode::AnimationSingleNode);
	}

	IdleSequence = LoadDummySequence(TEXT("Idle"));
	HitReactFrontSequence = LoadDummySequence(TEXT("HitReact_Front"));
	HitReactBackSequence = LoadDummySequence(TEXT("HitReact_Back"));
	HitReactLeftSequence = LoadDummySequence(TEXT("HitReact_Left"));
	HitReactRightSequence = LoadDummySequence(TEXT("HitReact_Right"));
	DeathSequence = LoadDummySequence(TEXT("Death"));

	if (HealthComponent)
	{
		const FSBCombatTuning Tuning = FSBCombatTuning::LoadFromCsv();
		HealthComponent->SetMaxHealth(Tuning.TrainingDummyHealth, true);
	}
}

void ASBTrainingDummy::BeginPlay()
{
	Super::BeginPlay();
	if (IdleSequence)
	{
		GetMesh()->PlayAnimation(IdleSequence, true);
	}
}

void ASBTrainingDummy::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	if (HitReactTimeRemaining > 0.0f)
	{
		HitReactTimeRemaining -= DeltaSeconds;
		if (HitReactTimeRemaining <= 0.0f && !IsDead() && IdleSequence)
		{
			GetMesh()->PlayAnimation(IdleSequence, true);
		}
	}
}

UAnimSequence* ASBTrainingDummy::LoadDummySequence(const TCHAR* SequenceName) const
{
	const FString Path = FString::Printf(TEXT("%s/%s.%s"), DummyAnimRoot, SequenceName, SequenceName);
	return Cast<UAnimSequence>(StaticLoadObject(UAnimSequence::StaticClass(), nullptr, *Path));
}

void ASBTrainingDummy::PlayOneShot(UAnimSequence* Sequence)
{
	if (!Sequence)
	{
		return;
	}
	GetMesh()->SetAnimationMode(EAnimationMode::AnimationSingleNode);
	GetMesh()->PlayAnimation(Sequence, false);
}

void ASBTrainingDummy::HandleHitReaction(float DamageAmount, AActor* DamageCauser)
{
	UAnimSequence* Sequence = SelectHitReactSequence(DamageCauser);
	PlayOneShot(Sequence);
	HitReactTimeRemaining = Sequence ? Sequence->GetPlayLength() : 0.8f;
}

void ASBTrainingDummy::HandleDeath()
{
	Super::HandleDeath();
	PlayOneShot(DeathSequence);
	HitReactTimeRemaining = 0.0f;
}

UAnimSequence* ASBTrainingDummy::SelectHitReactSequence(AActor* DamageCauser) const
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
