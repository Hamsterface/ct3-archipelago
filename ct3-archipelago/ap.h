#pragma once
#include "CT3Structs.h"
#include <string>

struct APConfig {
	const char* addr;
	const char* name;
	const char* pass;
};

void init_ap(APConfig conf);
void sendFareCheck(int map, int customer);
bool isValidCustomer(int map, int customer, PickupLocation location, int gameMode);
void sendLicense(int map);
void listenForMessage();
void say(std::string message);
bool isCXMissionUnlocked(int mission);
bool isCXMissionCleared(int mission);
void sendCXCheck(int mission);