#pragma once
#include <string>

enum MessageColors
{
	RED, GREEN, BLUE, ORANGE, GRAY, WHITE
};

const int hudColors[6][4] =
{
	{ 0xf8b8c0, 0xf8b8c0, 0xf86070, 0xf86070 },
	{ 0xa0e8a0, 0xa0e8a0, 0x00b858, 0x00b858 },
	{ 0x98e0f8, 0x98e0f8, 0x00a0f8, 0x00a0f8 },
	{ 0xf0a040, 0xf0a040, 0x805000, 0x805000 },
	{ 0xd8d8d8, 0xd8d8d8, 0xa0a0a0, 0xa0a0a0 },
	{ 0xf8f8f8, 0xf8f8f8, 0xd8d8d8, 0xd8d8d8 }
};

void setMessage(std::string message, int frames, MessageColors color);
void drawMessage(int x, int y, bool ceneterd);