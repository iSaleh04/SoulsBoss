using UnrealBuildTool;
using System.Collections.Generic;

public class SoulsBossTarget : TargetRules
{
	public SoulsBossTarget(TargetInfo Target) : base(Target)
	{
		Type = TargetType.Game;
		DefaultBuildSettings = BuildSettingsVersion.V7;
		IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_8;
		ExtraModuleNames.Add("SoulsBoss");
	}
}
