# Crazy Taxi 3 Archipelago
![Crazy Taxi 3 Archipelago Logo](https://repository-images.githubusercontent.com/1486386193/fcced182-c070-425b-89f7-07f005c781c0)

Crazy Taxi 3 is an arcade delivery racing game where you collect fares by driving customers around the city. Travel through fictional versions of San Franciso, Las Vegas, and New York City in a frantic dash to make as much cash as you can before the meter runs out!

## what is randomized

Collect items by driving customers to their destinations. Each customer pickup location has a different item.

Your items are the destinations the customers want to go to. Customers will only appear if you can go their destination. You will start with only a few destinations available to you, and as you collect more destinations more customers will ask for rides.

For example, the first customer on West Coast will only appear if you have found Cable Car Stop Top. Once you deliver the customer, you will be rewarded with an item from the pool, which could be a new destination.

## how to play

CT3 Archipelago has two game modes, you will need to play both to complete the game.

### free roam

In this mode, there is no time limit and you are free to cruise the city looking for customers to deliver. Customers whose fare you have already collected will not respawn, so if you see a customer, you know they have an item waiting for you. Use this mode to collect as many items as you can.

### arcade

Once you have enough destinations collected in Free Roam, put it to the test in Arcade. In this mode, the normal arcade rules of Crazy Taxi are live. All customers you have the destinations for will spawn, and it is up to you to deliver as many of them as you can before the time runs out. Fares taken in this mode will still reward items when you take a new customer.

## completing the game

In order to complete the game, you must achieve a Class S License in all three maps in Arcade mode. You will need a steady supply of customers to make enough cash, so only go for it once you have enough destinations to consistently find customers.

## what is "cash"?

There are 1000 customer pickups and only 110 destinations, so there can be a lot of junk items in the pool. These are called Cash for aesthetic reasons, but currently serve no gameplay purpose.

If every customer were included in the pool, there might be around a 9:1 ratio of junk to real items, and 1000 locations you would need to check. Use the "Junk Customers" setting to limit the number of extra customer pickups that will appear, and reduce the number of filler items sent to the multiworld.

# installation

Download [Ultimate ASI Loader](https://github.com/ThirteenAG/Ultimate-ASI-Loader/releases) (`dinput8.dll` for Win32) and place it in your Crazy Taxi 3 install folder, next to CT3.exe.

Create a folder named `Plugins/`, if one does not already exist.
Download the mod from the [Releases](https://github.com/Hamsterface/ct3-archipelago/releases) page and extract `ct3-archipelago.asi` and `APCpp.dll` into the `Plugins/` folder.

## setup

The first time the mod is run, it will create a config file at `Plugins/ct3-archipelago.ini`. This file contains the address, player name, and password that will be used to connect to the Archipelago server. By default, the game will try to connect to a local server as `Player1`.

Edit `ct3-archipelago.ini` to the appropriate settings for your server, then restart the game. If it connects successfully, you will see the server message appear at the bottom of the main menu.

# building from source
Clone the submodules recursively. Build APCpp via CMake. Build the solution with Visual Studio.