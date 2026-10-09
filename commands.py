def debugCommand(state):
    state["debugMode"] = True
    print("Modo debug activado")


def normalCommand(state):
    state["debugMode"] = False
    print("Modo debug desactivado")


def showEpisodeCommand(state):
    ...


def showMemoriesCommand(state):
    ...


def helpCommand(state):
    for command, info in commands.items():
        print(f"{command} - {info.get('hint')}")


commands = {
    "/debug": {
        "action": debugCommand,
        "hint": "Enable debug info"
    },
    "/normal": {
        "action": normalCommand,
        "hint": "Disable debug info"
    },
    # "/episode": showEpisodeCommand,
    # "/memories": showMemoriesCommand,
    "/help": {
        "action": helpCommand,
        "hint": "Show all commands"
    },
}

def handleCommand(command, state):
    command = commands.get(command)
    if not command:
        print("Comando no reconocido")
        return
    action = command.get("action")
    if action is None:
        return
    action(state)