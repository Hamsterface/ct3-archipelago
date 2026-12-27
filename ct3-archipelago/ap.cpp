#include "pch.h"
#include <string>
#include <format>
#include <thread>
#include "ap.h"
#include "../APCpp/Archipelago.h"
#include "hudmessage.h"
#include "nlohmann/json.hpp"
#include "CT3Structs.h"

#define MAX_DESTINATION 50
#define MAX_CUSTOMER 350

// 0-2 are West Coast, Glitter Oasis, Small Apple
// "Map 3" refers to Crazy X and arcade licenses
bool receivedItems[4][MAX_DESTINATION] = { false };
bool sentChecks[4][MAX_CUSTOMER] = { false };

int goal = -1;
int ssUnlock = 0;
int lvl3Unlock = 0;
int destinationPercentage = 100;

std::string prefix = AP_GetPrivateServerDataPrefix();

void clearAllItems()
{
    for (int map = 0; map < 4; map++)
    {
        for (int item = 0; item < MAX_DESTINATION; item++)
            receivedItems[map][item] = false;
        for (int check = 0; check < MAX_CUSTOMER; check++)
            sentChecks[map][check] = false;
    }
}

void receiveItem(int id, bool notify)
{
    id--; // Archipelago items are 1-indexed
    int map = 0;
    while (id >= MAX_DESTINATION)
    {
        id -= MAX_DESTINATION;
        map++;
        if (map >= 4) return;
    }
    receivedItems[map][id] = true;
}

void setLocationChecked(int id)
{
    id--; // Archipelago locations are 1-indexed
    int map = 0;
    while (id >= MAX_CUSTOMER)
    {
        id -= MAX_CUSTOMER;
        map++;
        if (map >= 4) return;
    }
    sentChecks[map][id] = true;

    if (goal == 0)
    {
        // Arcade goal sends if all three arcade modes are cleared
        if (sentChecks[3][25] && sentChecks[3][26] && sentChecks[3][27])
            AP_StoryComplete();
    }
    else if (goal == 1)
    {
        // S-S goal sends as soon as S-S is cleared
        // Right now this is never called because it is marked as an event location
        if (sentChecks[3][24]) AP_StoryComplete();
    }
    else if (goal == 2)
    {
        // Lvl 3 goal sends when 3-A, 3-B, and S-S are cleared
        if (sentChecks[3][22] && sentChecks[3][23] && sentChecks[3][24])
            AP_StoryComplete();
    }
}

void receiveReply(AP_SetReply reply)
{
    if (reply.key == prefix + "license")
    {
        if (goal != 0) return;
        int bits = *(int*)reply.value;
        if ((bits & 0b111) == 0b111)
        {
            setMessage("All complete! Sending goal...", 300, GREEN);
            AP_StoryComplete();
        }
    }
    else
    {
        setMessage("Reply from unknown key " + reply.key, 300, RED);
    }
}

void sendFareCheck(int map, int customer)
{
    int id = customer + map * MAX_CUSTOMER;
    
    AP_SendItem(id+1); // Archipelago items are 1-indexed
}

bool isValidCustomer(int map, int customer, PickupLocation location, int gameMode)
{
    if (gameMode == CRAZYX) return true;
    if (location.destinationData[0] == -1) return false;
    if (sentChecks[map][customer] && gameMode == FREE) return false;

    if (location.destinationData[4] == -1)
    {   // single rider
        int destination = location.destinationData[1];
        return receivedItems[map][destination];
    }

    for (int i = 0; i < 4; i++)
    {
        bool hasCustomer = ((1 << i) & location.customersBitfield) > 0;
        if (hasCustomer)
        {
            int destination = location.destinationData[i + 1];
            if (!receivedItems[map][destination]) return false;
        }
    }
    return true;
}

void sendLicense(int map)
{
    // Licenses are saved after the Crazy X levels
    sendFareCheck(3, 25 + map);
}

void listenForMessage()
{
    if (AP_IsMessagePending())
    {
        AP_Message* in = AP_GetLatestMessage();
        switch (in->type)
        {
        case AP_MessageType::ItemRecv:
            setMessage(in->text, 300, GREEN);
            break;
        case AP_MessageType::ItemSend:
            setMessage(in->text, 300, BLUE);
            break;
        case AP_MessageType::Countdown:
            setMessage(in->text, 300, RED);
            break;
        default:
            setMessage(in->text, 300, ORANGE);
        }
        AP_ClearLatestMessage();
    }
}

void setDisabledCustomers(std::string jsonRaw)
{
    using nlohmann::json;
    json data = json::parse(jsonRaw, nullptr, false);
    if (data.is_discarded() || !data.is_array())
    {
        setMessage("Received invalid customer data!", 300, RED);
        return;
    }

    for (int i = 0; i < data.size(); i++)
    {
        json customer = data[i];
        if (!customer.is_number_integer())
        {
            setMessage("Invalid customer data!", 300, RED);
            continue;
        }

        int id = customer.get<int>() - 1; // Archipelago locations are 1-indexed
        int map = 0;
        while (id >= MAX_CUSTOMER)
        {
            id -= MAX_CUSTOMER;
            map++;
            if (map >= 3)
            {
                setMessage("Invalid customer data!", 300, RED);
                continue;
            }
        }
        // add disabled customers to the delivered table to stop them
        // from showing up in free roam
        sentChecks[map][id] = true;
    }
}

void say(std::string message)
{
    AP_Say(message);
}

void loadSettings(std::string jsonRaw)
{
    using nlohmann::json;
    json data = json::parse(jsonRaw, nullptr, false);
    if (data.is_discarded() || !data.is_object())
    {
        setMessage("Received invalid setting data!", 300, RED);
        return;
    }

    json goal_J, ssUnlock_J, lvl3Unlock_J, destinationPercentage_J;
    try
    {
        goal_J = data.at("goal");
        ssUnlock_J = data.at("ss_unlock");
        lvl3Unlock_J = data.at("lvl3_unlock");
        destinationPercentage_J = data.at("destination_percentage");
    }
    catch (const json::out_of_range& e)
    {
        setMessage(e.what(), 300, RED);
        return;
    }

    if (!goal_J.is_number_integer() ||
        !ssUnlock_J.is_number_integer() ||
        !lvl3Unlock_J.is_number_integer() ||
        !destinationPercentage_J.is_number_integer())
    {
        setMessage("Malformed settings!", 300, RED);
        return;
    }

    goal = goal_J.get<int>();
    ssUnlock = ssUnlock_J.get<int>();
    lvl3Unlock = lvl3Unlock_J.get<int>();
    destinationPercentage = destinationPercentage_J.get<int>();
}

void init_ap(APConfig conf)
{
    AP_Init(conf.addr, "Crazy Taxi 3", conf.name, conf.pass);
    AP_SetItemRecvCallback(receiveItem);
    AP_SetItemClearCallback(clearAllItems);
    AP_SetLocationCheckedCallback(setLocationChecked);
    AP_RegisterSetReplyCallback(receiveReply);
    AP_RegisterSlotDataRawCallback("disabled_customers", setDisabledCustomers);
    AP_RegisterSlotDataRawCallback("settings", loadSettings);
    AP_Start();
}

bool isCXMissionUnlocked(int mission)
{
    if (mission < 12) return receivedItems[3][mission];
    if (mission < 17) return sentChecks[3][mission - 12] && sentChecks[3][mission - 11];
    if (mission < 22) return sentChecks[3][mission - 11] && sentChecks[3][mission - 10];
    if (mission == 22)
    {
        if (lvl3Unlock > 0)
        {
            // Check West Coast destinations
            int reqDests = 35 * destinationPercentage / 100;
            int foundDests = 0;
            for (int i = 0; i < 35; i++)
            {
                if (receivedItems[0][i]) foundDests++;
            }
            if (foundDests < reqDests) return false;
            if (lvl3Unlock == 1) return true;
        }
        int reqs[6] = { 12, 13, 14, 17, 18, 19 };
        for (int i = 0; i < 6; i++)
            if (!sentChecks[3][reqs[i]]) return false;
        return true;
    }
    if (mission == 23)
    {
        if (lvl3Unlock > 0)
        {
            // Check Glitter Oasis destinations
            int reqDests = 40 * destinationPercentage / 100;
            int foundDests = 0;
            for (int i = 0; i < 40; i++)
            {
                if (receivedItems[1][i]) foundDests++;
            }
            if (foundDests < reqDests) return false;
            if (lvl3Unlock == 1) return true;
        }
        int reqs[6] = { 14, 15, 16, 19, 20, 21 };
        for (int i = 0; i < 6; i++)
            if (!sentChecks[3][reqs[i]]) return false;
        return true;
    }
    if (mission == 24)
    {
        if (ssUnlock > 0)
        {
            // Check Small Apple destinations
            int reqDests = 35 * destinationPercentage / 100;
            int foundDests = 0;
            for (int i = 0; i < 35; i++)
            {
                if (receivedItems[2][i]) foundDests++;
            }
            if (foundDests < reqDests) return false;
            if (ssUnlock == 1) return true;
        }
        return sentChecks[3][22] && sentChecks[3][23];
    }
    return false;
}

bool isCXMissionCleared(int mission)
{
    return sentChecks[3][mission];
}

void sendCXCheck(int mission)
{
    if (mission == 24 && goal == 1)
    {
        // Because this is marked as an event location if it's the goal
        // we need to clear it here.
        AP_StoryComplete();
    }
    sendFareCheck(3, mission);
}