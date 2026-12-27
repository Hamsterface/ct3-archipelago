#include "pch.h"
#include "hudmessage.h"
#include "CT3Functions.h"
#include "CT3Variables.h"
#include <string>

std::string message = "";
int frames = 0;
MessageColors color = MessageColors::WHITE;

void setMessage(std::string messageToDisplay, int framesToDisplay, MessageColors colorToDisplay)
{
	// prioritize keeping errors on screen
	if (frames > 0 && color == RED && colorToDisplay != RED) return;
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