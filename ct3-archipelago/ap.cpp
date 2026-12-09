#include "pch.h"
#include <string>
#include <format>
#include <thread>
#include "ap.h"
#include "../APCpp/Archipelago.h"
#include "hudmessage.h"
#include "nlohmann/json.hpp"

const int locationCount[3] = { 35, 40, 35 };
const int customerCount[3] = { 323, 350, 329 };

bool unlockedLocations[3][256] = { false };
bool deliveredCustomers[3][500] = { false };

std::string prefix = AP_GetPrivateServerDataPrefix();

void clearAllItems()
{
    for (int map = 0; map < 3; map++)
    {
        for (int location = 0; location < 256; location++)
        {
            unlockedLocations[map][location] = false;
        }
        for (int customer = 0; customer < 500; customer++)
        {
            deliveredCustomers[map][customer] = false;
        }
    }
}

void receiveItem(int id, bool notify)
{
    id--; // Archipelago items are 1-indexed
    int map = 0;
    while (id >= locationCount[map])
    {
        id -= locationCount[map];
        map++;
        if (map >= 3) return;
    }
    unlockedLocations[map][id] = true;
}

void setLocationChecked(int id)
{
    id--; // Archipelago locations are 1-indexed
    int map = 0;
    while (id >= customerCount[map])
    {
        id -= customerCount[map];
        map++;
        if (map >= 3) return;
    }
    deliveredCustomers[map][id] = true;
}

void receiveReply(AP_SetReply reply)
{
    if (reply.key == prefix + "license")
    {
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
    int id = customer;
    for (int i = 0; i < map; i++)
    {
        id += customerCount[i];
    }
    AP_SendItem(id+1); // Archipelago items are 1-indexed
}

bool isValidCustomer(int map, int customer, PickupLocation location, int gameMode)
{
    if (gameMode == CRAZYX) return true;
    if (location.destinationData[0] == -1) return false;
    if (deliveredCustomers[map][customer] && gameMode == FREE) return false;

    if (location.destinationData[4] == -1)
    {   // single rider
        int destination = location.destinationData[1];
        return unlockedLocations[map][destination];
    }

    for (int i = 0; i < 4; i++)
    {
        bool hasCustomer = ((1 << i) & location.customersBitfield) > 0;
        if (hasCustomer)
        {
            int destination = location.destinationData[i + 1];
            if (!unlockedLocations[map][destination]) return false;
        }
    }
    return true;
}

void sendLicense(int map)
{
    int bits = 1 << map;

    AP_SetServerDataRequest set;
    set.key = prefix + "license";
    set.type = AP_DataType::Int;
    set.default_value = 0;
    set.operations = { { "or", &bits } };
    set.want_reply = true;
    AP_SetServerData(&set);

    const char* mapNames[3] = {"West Coast", "Glitter Oasis", "Small Apple"};
    setMessage(std::format("{} Arcade Mode Clear!", mapNames[map]), 300, GREEN);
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
        setMessage("Received invalid slot data!", 300, RED);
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
        while (id >= customerCount[map])
        {
            id -= customerCount[map];
            map++;
            if (map >= 3)
            {
                setMessage("Invalid customer data!", 300, RED);
                continue;
            }
        }
        // add disabled customers to the delivered table to stop them
        // from showing up in free roam
        deliveredCustomers[map][id] = true;
    }
}

void say(std::string message)
{
    AP_Say(message);
}

void init_ap(APConfig conf)
{
    AP_Init(conf.addr, "Crazy Taxi 3", conf.name, conf.pass);
    AP_SetItemRecvCallback(receiveItem);
    AP_SetItemClearCallback(clearAllItems);
    AP_SetLocationCheckedCallback(setLocationChecked);
    AP_RegisterSetReplyCallback(receiveReply);
    AP_RegisterSlotDataRawCallback("disabled_customers", setDisabledCustomers);
    AP_Start();
}