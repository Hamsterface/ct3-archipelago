#include "pch.h"

#include <windows.h>
#include <string>
#include <format>
#include "MemAccess.h"
#include "CT3Structs.h"
#include "CT3Variables.h"
#include "CT3Functions.h"
#include "ap.h"
#include "readini.h"
#include "hudmessage.h"

#define MAX_CUSTOMERS 350

float distToCustomer = 0;

float distanceSquared(Vector3 a, Vector3 b)
{
    float dx = a.x - b.x, dy = a.y - b.y, dz = a.z - b.z;
    return dx * dx + dy * dy + dz * dz;
}

// returns -1 if there are no valid customers
int nearestValidPickup(Vector3 here, float maxRadius)
{
    int result = -1;
    float nearDist2 = maxRadius * maxRadius;
    for (int i = 0; i < MAX_CUSTOMERS; i++)
    {
        PickupLocation location = PickupDataArray[i];
        if (isValidCustomer(CurrentMap, i, location, GameMode))
        {
            float d2 = distanceSquared(here, location.pos);
            if (d2 < nearDist2)
            {
                result = i;
                nearDist2 = d2;
            }
        }
    }
    distToCustomer = sqrt(nearDist2);
    return result;
}

float lastDist = INFINITY;

// Disable timer in free roam
int* timeAttackTimerHook() {
    if (GameMode == FREE)
    {
        GameTime = 10800; // Set timer to always 3 minutes
        TimeSinceFare = 0; // Do not warn the player to pick up customers
        DistanceDrivenDifficulty = 10; // Disable easy early-game fare timer
        FrameCountDifficulty = 0; // Disable difficulty increase over time

        if (!HaveCustomer)
        {
            int nearestCustomer = nearestValidPickup(PlayerPosition, INFINITY);
            const int* color = hudColors[ORANGE];
            if (distToCustomer < lastDist) color = hudColors[GREEN];
            else if (distToCustomer > lastDist) color = hudColors[RED];
            lastDist = distToCustomer;
            SetHUDTextFont(HUDTextContext, 5);
            SetHUDTextStyle(3);
            SetHUDTextColor(color);
            SetHUDTextPos(HUDTextContext, 30, 30);
            if (nearestCustomer >= 0)
                DrawHUDText(HUDTextContext, std::format("{}m to Fare {}", int(distToCustomer*.1), nearestCustomer+1).c_str());
            else
                DrawHUDText(HUDTextContext, "No Customers Available");
        }
        return nullptr;
    }
    return DrawTimer_TimeAttack();
}

int currentCustomer = -1;

int startFareHook(float a1) 
{
    if (GameMode == ARCADE || GameMode == FREE)
    {
        currentCustomer = nearestValidPickup(PlayerPosition, 200);
        if (currentCustomer < 0)
        {
            setMessage("Picked Up Unknown Customer", 300, RED);
        }
    }
    return StartFare(a1);
}

void updateValidCustomers()
{
    if (GameMode == CRAZYX) return;
    for (int i = 0; i < MAX_CUSTOMERS; i++)
    {
        PickupLocation location = PickupDataArray[i];
        if (location.destinationData[0] != -1)
        {
            CustomerSpawnData* spawnData = &CustomerSpawnDataArray[i];
            if (isValidCustomer(CurrentMap, i, location, GameMode))
            {
                // spawn newly valid customers
                if (spawnData->state == -2) spawnData->state = 0;
                // respawn failed fares in free roam
                if (GameMode == FREE && spawnData->state == -1) spawnData->state = 0;
            }
            else
            {
                // mark customer with special state to say they could be valid later
                if (spawnData->state == 0) spawnData->state = -2;
            }
        }
    }
}

CustomerSpawnData* fillSpawnDataHook()
{
    CustomerSpawnData* result = FillCustomerSpawnData();
    updateValidCustomers();
    return result;
}

int completeFareHook()
{
    if (currentCustomer >= 0)
    {
        sendFareCheck(CurrentMap, currentCustomer);
    }

    return CompleteFare();
}

int __stdcall arcadeLicenseHook(int score)
{
    ArcadeLicense license = GetLicense(score);
    if (license <= CLASS_S)
    {
        sendLicense(CurrentMap);
    }
    return license;
}

int drawHUDHook()
{
    // we'll put onframe functions here as well
    updateValidCustomers();

    listenForMessage();
    drawMessage(320, 410, true);
    return DrawHUD();
}

int drawMenuHook()
{
    int out = DrawMenus();
    listenForMessage();
    drawMessage(10, 380, false);
    return out;
}

void unprotect()
{
    DWORD previous;
    bool success = VirtualProtect((void*)0x53b354, 0xb08e0, PAGE_EXECUTE_READWRITE, &previous);
    if (!success)
    {
        std::wstring error = std::wstring(L"Error unprotecting text data: ") + std::to_wstring(GetLastError());
        MessageBoxW(nullptr, error.c_str(), L"CT3 Archipelago", MB_ICONERROR);
    }
}

// Hook all necessary function calls
void Init()
{
    unprotect();

    // DrawMenu call is a data pointer, so we replace the table entry
    uint8_t bytes[4];
    *(int32_t*)(bytes) = (int32_t)drawMenuHook;
    WriteData((void*)0x69064c, bytes);
    // DrawHUD
    WriteCall((void*)0x44056b, drawHUDHook);
    // ReadFromFile, when customer data loaded
    WriteCall((void*)0x476535, fillSpawnDataHook);

    // Disable random destinations, currently always chooses first choice
    WriteData<21>((void*)0x4768b9, 0x90); // locationdata pointer in edi
    WriteData<1>((void*)0x4768ce, 0xBA); // mov edx 0
    WriteData<4>((void*)0x4768cf, 0x00);

    WriteData<21>((void*)0x4765c6, 0x90);
    WriteData<1>((void*)0x4765db, 0xBA); // mov edx 0
    WriteData<4>((void*)0x4765dc, 0x00);

    // Run customer pickup logic
    WriteCall((void*)0x475bb4, startFareHook);
    // Run customer dropoff logic
    WriteCall((void*)0x475e37, completeFareHook);

    // Disable timer in free roam
    WriteCall((void*)0x47277f, timeAttackTimerHook);

    WriteCall((void*)0x49922f, arcadeLicenseHook);

    uint8_t textArcade[7] = "ARCADE";
    uint8_t textFreeRoam[10] = "FREE ROAM";
    uint8_t textDisabled[1] = "";

    WriteData((void*)0x547edc, textDisabled);
    WriteData((void*)0x547ee8, textDisabled);
    WriteData((void*)0x547efc, textDisabled);
    WriteData((void*)0x547f10, textFreeRoam);
    WriteData((void*)0x547f24, textArcade);

    APConfig conf = readAPConfig("ct3-archipelago.ini");
    init_ap(conf);
}

void InitOnce()
{
    static std::once_flag once;
    std::call_once(once, Init);
}

BOOL WINAPI DllMain(HINSTANCE, DWORD reason, LPVOID)
{
    if (reason == DLL_PROCESS_ATTACH) InitOnce();
    return TRUE;
}