#pragma once

#include "MemAccess.h"
#include "CT3Structs.h"

FunctionPointer(int, StartFare, (float a1), 0x473670);
FunctionPointer(int, CompleteFare, (), 0x473820);

ThiscallFunctionPointer(int, SetHUDTextFont, (void* _this, int font), 0x4690f0);
StdcallFunctionPointer(int, SetHUDTextStyle, (int style), 0x469b20);
// four colors, gradient clockwise from top-left, rgb e.g. 0xffff00 is yellow
StdcallFunctionPointer(void*, SetHUDTextColor, (const int rgb[]), 0x469a60);
ThiscallFunctionPointer(void, SetHUDTextPos, (void* _this, int x, int y), 0x4696b0);
ThiscallFunctionPointer(int, DrawHUDTextCentered, (void* _this, const char* text), 0x469f90);
ThiscallFunctionPointer(double, DrawHUDText, (void* _this, const char* text), 0x469bf0);

FunctionPointer(int, DrawHUD, (), 0x4725f0);
FunctionPointer(int*, DrawTimer_TimeAttack, (), 0x46dc00);
FunctionPointer(int, DrawMenus, (), 0x47ad00);

FunctionPointer(bool, ReadFromFile, (char* filename, void* buffer), 0x407bb0);
FunctionPointer(CustomerSpawnData*, FillCustomerSpawnData, (), 0x4761b0);

StdcallFunctionPointer(ArcadeLicense, GetLicense, (int score), 0x498f20);