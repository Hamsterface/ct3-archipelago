#pragma once

#include "MemAccess.h"

FunctionPointer(bool, AcceptPressed, (), 0x45BE30);
ThiscallFunctionPointer(int, DrawCXLevelNames, (void* this_, int* selected), 0x47c4a0);
StdcallFunctionPointer(int, MissionIDtoLevel, (int* id), 0x47b110);
ThiscallFunctionPointer(char, UnlockCXLevels, (void* this_), 0x47b410);
FunctionPointer(int, MissionClear, (int a1, char* a2), 0x485d00);
DataArray(char, CXUnlockData, 0x6906a0, 126);
DataPointer(int, FramesSinceClear, 0x7c3e8c);
DataPointer(int, CurrentMission, 0x7bc350);

bool selectCXMission();
void showCXLevels();
int __cdecl missionClearHook(int a1, char* a2);