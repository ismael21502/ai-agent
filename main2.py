
from dotenv import load_dotenv
import time
import sys

from commands import Agent

from state import State
from agent.graph.agentGraph import AgentGraph, AgentConfig


# startAgent = time.perf_counter()

load_dotenv()

# ---------------------------------------------------------
# Modelo
# ---------------------------------------------------------
# nvidia/nemotron-3-ultra-550b-a55b:free
# openrouter/free
# qwen/qwen3.5-9b

# model = ChatOpenAI(
#     model="openrouter/free",
#     base_url="https://openrouter.ai/api/v1",
#     api_key=os.getenv("OPENAI_API_KEY"),
#     temperature=0
# )

# model = ChatOpenAI(
#     model="qwen/qwen3.8-27b",
#     base_url="https://api.groq.com/openai/v1",
#     api_key=os.getenv("GROQ_API_KEY"),
#     temperature=0
# )

# ---------------------------------------------------------
# Timing decorator for nodes
# ---------------------------------------------------------
def timed_node(node_name: str):
    """Decorator to measure execution time of a node."""
    def decorator(func):
        def wrapper(state: State):
            start = time.perf_counter()
            result = func(state)
            elapsed = time.perf_counter() - start
            
            # Store timing in state
            node_timings = state.get("node_timings", {})
            node_timings[node_name] = elapsed
            result["node_timings"] = node_timings
            
            # print(f"{node_name}: {elapsed:.4f}s")
            return result
        return wrapper
    return decorator

graph = AgentGraph(None).graph
# ---------------------------------------------------------
# Ejecutar
# ---------------------------------------------------------

def getUserInput():
    """Get user input from console."""
    print("\n" + "=" * 60)
    print("Ingresa tu mensaje (presiona Enter para enviar, Ctrl+C para salir):")
    print("=" * 60)
    try:
        userInput = input("> ").strip()
        if not userInput:
            print("Mensaje vacío. Intenta de nuevo.")
            return getUserInput()
        return userInput
    except KeyboardInterrupt:
        print("\n\nSaliendo...")
        sys.exit(0)
    except EOFError:
        print("\n\nSaliendo...")
        sys.exit(0)
def printResult(result):
    messages = result.get("messages", [])
    for message in reversed(messages):
        message_type = message.__class__.__name__
        if message_type == "AIMessage":
            tool_calls = getattr(message, "tool_calls", [])
            if not tool_calls:
                content = getattr(message, "content", "")
                if content:
                    print(f"\nAgente: {content}\n")
                    return
    print("\nAgente: [Sin respuesta]\n")
def printDebugResult(result):
    messages = result["messages"]
    print("\n" + "=" * 76)
    print("                              AGENT TRACE")
    print("=" * 76)
    total_input_tokens = 0
    total_output_tokens = 0
    total_llm_time = 0
    total_tool_calls = 0
    llm_calls = 0
    empty_responses = 0
    tools_used = []
    for i, message in enumerate(messages):
        message_type = message.__class__.__name__
        print(f"\n[{i}] {message_type}")
        print("-" * 76)
        # ---------------------------------------------------------
        # Human message
        # ---------------------------------------------------------
        if message_type == "HumanMessage":
            print(f"Usuario: {message.content}")
        # ---------------------------------------------------------
        # AI message
        # ---------------------------------------------------------
        elif message_type == "AIMessage":
            # DEBUG
            # from pprint import pprint
            # print("\\nDEBUG - AIMessage completo:")
            # pprint(message.model_dump(), sort_dicts=False)
            llm_calls += 1
            content = getattr(message, "content", "")
            tool_calls = getattr(message, "tool_calls", [])
            metadata = getattr(message, "response_metadata", {}) or {}
            usage = getattr(message, "usage_metadata", {}) or {}
            # -----------------------------------------------------
            # Tokens
            # -----------------------------------------------------
            input_tokens = (
                usage.get("input_tokens")
                or metadata.get("prompt_eval_count")
                or 0
            )
            output_tokens = (
                usage.get("output_tokens")
                or metadata.get("eval_count")
                or 0
            )
            total_input_tokens += input_tokens
            total_output_tokens += output_tokens
            # -----------------------------------------------------
            # Tiempos de Ollama
            # Los valores de Ollama están en nanosegundos
            # -----------------------------------------------------
            total_duration = metadata.get("total_duration")
            load_duration = metadata.get("load_duration")
            prompt_duration = metadata.get("prompt_eval_duration")
            eval_duration = metadata.get("eval_duration")
            def ns_to_seconds(value):
                if value is None:
                    return None
                return value / 1_000_000_000
            total_s = ns_to_seconds(total_duration)
            load_s = ns_to_seconds(load_duration)
            prompt_s = ns_to_seconds(prompt_duration)
            eval_s = ns_to_seconds(eval_duration)
            if total_s is not None:
                total_llm_time += total_s
            # -----------------------------------------------------
            # TPS
            # -----------------------------------------------------
            input_tps = (
                input_tokens / prompt_s
                if input_tokens and prompt_s and prompt_s > 0
                else None
            )
            output_tps = (
                output_tokens / eval_s
                if output_tokens and eval_s and eval_s > 0
                else None
            )
            # -----------------------------------------------------
            # Mostrar estadísticas de la llamada
            # -----------------------------------------------------
            print("LLM call:")
            if total_s is not None:
                print(f"  Tiempo total:     {total_s:.2f} s")
            if load_s is not None:
                print(f"  Carga modelo:     {load_s:.2f} s")
            if prompt_s is not None:
                print(f"  Procesamiento:    {prompt_s:.2f} s")
            if eval_s is not None:
                print(f"  Generación:       {eval_s:.2f} s")
            if input_tokens:
                print(f"  Input tokens:     {input_tokens:,}")
            if output_tokens:
                print(f"  Output tokens:    {output_tokens:,}")
            if input_tps is not None:
                print(f"  Input TPS:        {input_tps:.1f}")
            if output_tps is not None:
                print(f"  Output TPS:       {output_tps:.1f}")
            # -----------------------------------------------------
            # Tool calls
            # -----------------------------------------------------
            if tool_calls:
                print("\nTool calls:")
                for call in tool_calls:
                    name = call.get("name", "unknown")
                    args = call.get("args", {})
                    call_id = call.get("id")
                    total_tool_calls += 1
                    if name not in tools_used:
                        tools_used.append(name)
                    print(f"  → {name}")
                    if args:
                        for key, value in args.items():
                            print(f"      {key}: {value}")
                    if call_id:
                        print(f"      id: {call_id}")
            # -----------------------------------------------------
            # Respuesta final
            # -----------------------------------------------------
            if content:
                print("\nContenido:")
                print(content)
            elif not tool_calls:
                empty_responses += 1
                print("\n⚠ ADVERTENCIA: AIMessage vacío")
                metadata = getattr(message, "response_metadata", {}) or {}
                print("\nMotivo: ", metadata.get("done_reason"))
                # Puede ser útil si Ollama/LangChain puso reasoning
                # en otro campo.
                additional_kwargs = getattr(
                    message,
                    "additional_kwargs",
                    {}
                ) or {}
                if additional_kwargs:
                    print("  additional_kwargs:")
                    print(f"    {additional_kwargs}")
        # ---------------------------------------------------------
        # Tool message
        # ---------------------------------------------------------
        elif message_type == "ToolMessage":
            tool_name = getattr(message, "name", "unknown")
            content = getattr(message, "content", "")
            print(f"Tool: {tool_name}")
            print("Resultado:")
            print(content)
        # ---------------------------------------------------------
        # Cualquier otro tipo de mensaje
        # ---------------------------------------------------------
        else:
            content = getattr(message, "content", "")
            if content:
                print(f"Contenido:\\n{content}")
    # =============================================================
    # RESUMEN
    # =============================================================
    print("\n" + "=" * 76)
    print("                               SUMMARY")
    print("=" * 76)
    print(f"LLM calls:          {llm_calls}")
    print(f"Tool calls:         {total_tool_calls}")
    if tools_used:
        print(f"Tools usadas:       {', '.join(tools_used)}")
    else:
        print("Tools usadas:       Ninguna")
    print(f"Input tokens:       {total_input_tokens:,}")
    print(f"Output tokens:      {total_output_tokens:,}")
    print(f"Total tokens:       {total_input_tokens + total_output_tokens:,}")
    if total_llm_time > 0:
        print(f"Tiempo LLM:         {total_llm_time:.2f} s")
    if empty_responses:
        print(f"Respuestas vacías:  ⚠ {empty_responses}")
    # ---------------------------------------------------------
    # Node timing summary
    # ---------------------------------------------------------
    node_timings = result.get("node_timings", {})
    if node_timings:
        print("\n" + "-" * 76)
        print("                         NODE TIMINGS")
        print("-" * 76)
        total_node_time = 0
        for node_name, elapsed in node_timings.items():
            print(f"  {node_name:<20} {elapsed:.4f}s")
            total_node_time += elapsed
        print("-" * 76)
        print(f"  {'TOTAL':<20} {total_node_time:.4f}s")
    print("=" * 76)

if __name__ == "__main__":
    agentState = Agent()
    state = {
        "debugMode": False
    }
    while True:
        # Get user input from console
        userMessage = getUserInput()
        command = userMessage.strip().lower()

        if command.startswith("/"):
            # handleCommand(command, state)
            agentState.handleCommand(command)
            continue
        # print(f"\nProcesando: \"{userMessage}\"\n")
        start = time.perf_counter()
        try:
            result = graph.invoke({
                "messages": [
                    {
                        "role": "user",
                        "content": userMessage
                    }
                ],
                "memories": [],
                "currentEpisode": None,
                "node_timings": {}
            })
        except Exception as e:
            print("Ocurrió un error en la ejecución: ", e)
            continue
        elapsed = time.perf_counter() - start
        if agentState.debugMode:
            printDebugResult(result)
        else:
            printResult(result)
        # endAgent = time.perf_counter()
        # print(f"\nTotal execution time: {endAgent - startAgent:.2f}s")
        print(f"Graph execution time: {elapsed:.2f}s")