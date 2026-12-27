#include "pch.h"
#include "crazyx.h"
#include "CT3Variables.h"
#include "ap.h"
#include "hudmessage.h"

bool selectCXMission()
{
	// overwrites a button check, so handle that first
	if (!AcceptPressed()) return false;

	// here we will check if a level is playable, right now we'll accept every other one
	// the menu ids are top-to-bottom but levels are in unlock order
	int level = MissionIDtoLevel((int*)((int)MenuHandler+0x314));
	return isCXMissionUnlocked(level);
}

void showCXLevels()
{
	// display only unlocked levels
	for (int i = 0; i < 25; i++)
	{
		int level = MissionIDtoLevel(&i);
		// byte 1 is unlocked flag
		CXUnlockData[i * 5 + 1] = isCXMissionUnlocked(level);
		// byte 4 is cleared flag
		CXUnlockData[i * 5 + 4] = isCXMissionCleared(level);
	}
	DrawCXLevelNames((void*)((int)MenuHandler + 0x288), (int*)((int)MenuHandler + 0x314));

	// then unlock all levels so cursor can move normally
	for (int i = 0; i < 25; i++)
		CXUnlockData[i * 5 + 1] = 1;
}

int __cdecl missionClearHook(int a1, char* a2)
{
	if (FramesSinceClear == 0)
	{
		sendCXCheck(CurrentMission);
	}
	return MissionClear(a1, a2);
}