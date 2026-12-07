#include "pch.h"
#include "hudmessage.h"
#include "CT3Functions.h"
#include "CT3Variables.h"
#include <string>

std::string message = "";
int frames = 0;
MessageColors color = MessageColors::WHITE;

int hudColors[6][4] =
{
	{ 0xf8b8c0, 0xf8b8c0, 0xf86070, 0xf86070 },
	{ 0xa0e8a0, 0xa0e8a0, 0x00b858, 0x00b858 },
	{ 0x98e0f8, 0x98e0f8, 0x00a0f8, 0x00a0f8 },
	{ 0xf0a040, 0xf0a040, 0x805000, 0x805000 },
	{ 0xd8d8d8, 0xd8d8d8, 0xa0a0a0, 0xa0a0a0 },
	{ 0xf8f8f8, 0xf8f8f8, 0xd8d8d8, 0xd8d8d8 }
};

void setMessage(std::string messageToDisplay, int framesToDisplay, MessageColors colorToDisplay)
{
	message = messageToDisplay;
	frames = framesToDisplay;
	color = colorToDisplay;
}

void drawMessage(int x, int y, bool centered)
{
	if (frames <= 0) return;
	SetHUDTextFont(HUDTextContext, 5);
	SetHUDTextStyle(3);
	SetHUDTextColor(hudColors[color]);
	SetHUDTextPos(HUDTextContext, x, y);
	if (centered)
	{
		DrawHUDTextCentered(HUDTextContext, message.c_str());
	}
	else
	{
		DrawHUDText(HUDTextContext, message.c_str());
	}
	frames--;
}