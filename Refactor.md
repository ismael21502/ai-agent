Agent graph debe solo crear el grafo

agent.py: exclusivamente la función que ejecuta el modelo.
tools.py: registro y configuración de herramientas. ¿Debo generar ahí el agentModel con bindTools?
environment.py: información del entorno del usuario. 

Modificar State para incorporar environment.