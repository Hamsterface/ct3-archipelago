#pragma once

struct Vector3
{
    float x, y, z;
};

struct PickupLocation
{
    Vector3 pos;
    char destinationData[13];
    char gap;
    int16_t customersBitfield;
};

struct CustomerSpawnData
{
    int state;
    int zone;
    float distance[3];
    int pad;
};

enum CT3Map
{
    WEST_COAST, GLITTER_OASIS, SMALL_APPLE, OTHER
};

enum GameModes
{
    ARCADE, ATTRACT, FREE, CRAZYX
};

enum ArcadeLicense
{
    MENTAL, LOCO, CRAZY, AWESOME,
    CLASS_S, CLASS_A, CLASS_B, CLASS_C,
    CLASS_D, CLASS_E, NO_LICENSE
};

const PickupLocation EMPTY_LOCATION = { 0.f, 0.f, 0.f,{ -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1 }, 0x00, 0x0FFF };