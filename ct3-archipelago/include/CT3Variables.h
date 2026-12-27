#pragma once
#include "MemAccess.h"
#include "CT3Structs.h"

DataPointer(GameModes, GameMode, 0x7bc34c);
DataPointer(CT3Map, CurrentMap, 0x7bc354);
DataPointer(Vector3, PlayerPosition, 0x71ebb4);
DataPointer(int, Score, 0x7bd310);
DataPointer(int, GameTime, 0x7bd2fc);
DataPointer(int, TimeSinceFare, 0x7bd354);
DataPointer(int, DistanceDrivenDifficulty, 0x7bd32c);
DataPointer(int, FrameCountDifficulty, 0x7bd2f8);
DataPointer(int, HaveCustomer, 0x7bd2f4);

DataPointer(PickupLocation*, PickupDataArray, 0x7c31ec);
DataArray(PickupLocation, LoadedPickupLocations, 0x7bda50, 500);
DataArray(CustomerSpawnData, CustomerSpawnDataArray, 0x7c1110, 350);

DataPointer(void*, HUDTextContext, 0x7bd29c);
DataPointer(void*, MenuHandler, 0x7c3c14);