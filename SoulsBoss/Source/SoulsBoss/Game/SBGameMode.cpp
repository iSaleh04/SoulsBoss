#include "SBGameMode.h"
#include "../Characters/SBPlayerCharacter.h"

ASBGameMode::ASBGameMode()
{
	DefaultPawnClass = ASBPlayerCharacter::StaticClass();
}
