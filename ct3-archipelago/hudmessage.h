#pragma once
#include <string>

enum MessageColors
{
	RED, GREEN, BLUE, ORANGE, GRAY, WHITE
};

void setMessage(std::string message, int frames, MessageColors color);
void drawMessage(int x, int y, bool ceneterd);