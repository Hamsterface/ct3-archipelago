# Crazy Taxi 3 Archipelago
## How it works
Customer destinations are shuffled into the item pool. Only customers that want to go to a collected destination will spawn.
Each customer has a check. Deliver customers to their destinations to receive items, including more destinations.
Select "Play for X Minutes" to enter free roam mode. There will be no game timer, allowing you to collect fares more easily. Customers whose fares you have already collected will no longer spawn.
In Arcade mode, all customers you have the destination for will spawn, so you can go for a score attack with your current collection of destinations. Fares completed during this mode will still count for checks.
Currently, Crazy X missions are not randomized.

There is currently no goal implemented.

## How to install
Install an ASI loader, such as [Ultimate ASI Loader](https://github.com/ThirteenAG/Ultimate-ASI-Loader). Create a `Plugins/` folder if one does not exist. Extract ct3-archipelago.asi and APCPP.dll into the plugins folder.

## Building from source
Clone the submodules recursively. Build APCpp via CMake. Build the solution with Visual Studio.