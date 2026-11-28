# Añadir maxSteps al agente
# De hecho, podría añadir una clase Agente que guarde el estado (debugMode, mainModel tal vez, maxSteps y/o maxTokens)
# Al hacer ctrl + C estaría bien imprimir los mensajes hasta donde se quedó el agente
class Agent():
    def __init__(self):
        self.debugMode = False
        self.commands = {
            "/debug": {
                "action": lambda: self.setDebug(True),
                "hint": "Enable debug info"
            },
            "/normal": {
                "action": lambda: self.setDebug(False),
                "hint": "Disable debug info"
            },
            # "/episode": showEpisodeCommand,
            # "/memories": showMemoriesCommand,
            "/help": {
                "action": self.helpCommand,
                "hint": "Show all commands"
            },
        }
    def setDebug(self, isDebug: bool):
        self.debugMode = isDebug
        print("Modo debug activado" if isDebug else "Modo debug desactivado")
    def helpCommand(self):
        for command, info in self.commands.items():
            print(f"{command} - {info.get('hint')}")
    def handleCommand(self, command):
        command = self.commands.get(command)
        if not command:
            print("Comando no reconocido")
            return
        action = command.get("action")
        if action is None:
            return
        action()

def showEpisodeCommand():
    ...


def showMemoriesCommand():
    ...

if __name__ == "__main__":
    agent = Agent()

    while True:
        command = input("Escribe tu comando: ")
        agent.handleCommand(command)