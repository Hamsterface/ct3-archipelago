#include "pch.h"
#include "readini.h"
#include "../simpleini/SimpleIni.h"
#include "ap.h"

APConfig defaultConfig = { "localhost", "Player1", "" };

void generateTemplateIni(const char* filename) {
	CSimpleIniA ini;

	ini.SetValue("Archipelago", "Address", defaultConfig.addr, "# Host server address");
	ini.SetValue("Archipelago", "Player", defaultConfig.name, "# Player name");
	ini.SetValue("Archipelago", "Password", defaultConfig.pass, "# Server password");

	ini.SaveFile(filename);
}


APConfig readAPConfig(const char* filename)
{
	CSimpleIniA ini;
	ini.SetUnicode();

	SI_Error rc = ini.LoadFile(filename);
	if (rc < 0 || ini.IsEmpty())
	{
		generateTemplateIni(filename);
		return defaultConfig;
	}

	APConfig config;
	config.addr = ini.GetValue("Archipelago", "Address", "localhost");
	config.name = ini.GetValue("Archipelago", "Player", "Player1");
	config.pass = ini.GetValue("Archipelago", "Password", "");

	return config;
}
