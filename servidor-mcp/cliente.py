"""Cliente MCP creado (práctica 1c). Mismo nivel en carpeta que servidor.py

"""

"""
Cliente MCP de AgentCheck.

Se conecta a servidor.py, consulta sus herramientas
y clasifica la solicitud número 1.
"""

import asyncio
import shutil
import sys
import tempfile
from contextlib import AsyncExitStack
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


# 1. Localizamos los archivos
#Le estamos diciendo al cliente: «Busca el archivo servidor.py que está en mi misma carpeta».

AQUI = Path(__file__).resolve().parent
SERVIDOR = AQUI / "servidor.py"


# 2. Creamos nuestro cliente MCP
class MCPClient:

    def __init__(self, params):
        self._params = params
        self._pila = AsyncExitStack()
        self._sesion = None

    async def __aenter__(self):

        # Arrancamos el servidor
        leer, escribir = await self._pila.enter_async_context(
            stdio_client(self._params)
        )

        # Creamos la sesión MCP
        self._sesion = await self._pila.enter_async_context(
            ClientSession(leer, escribir)
        )

        # Inicializamos la conexión
        await self._sesion.initialize()

        return self

    async def __aexit__(self, *error):
        await self._pila.aclose()

    # Consultar las herramientas del servidor
    async def list_tools(self):
        return (await self._sesion.list_tools()).tools

    # Ejecutar una herramienta del servidor
    async def call_tool(self, nombre, datos):
        return await self._sesion.call_tool(nombre, datos)


# 3. Función principal
async def main():

    # Creamos una carpeta temporal para no modificar
    # los mensajes originales
    with tempfile.TemporaryDirectory() as carpeta:

        tmp = Path(carpeta)

        shutil.copy(
            AQUI / "ejemplo" / "mensajes.json",
            tmp / "mensajes.json"
        )

        # Indicamos cómo arrancar el servidor
        params = StdioServerParameters(
            command=sys.executable,
            args=[str(SERVIDOR)],
            env={
                "BANDEJA": str(tmp / "mensajes.json"),
                "BANDEJA_HTML": str(tmp / "bandeja.html")
            }
        )

        # Nos conectamos al servidor
        # Es como abrir una conversación entre dos programas. El cliente inicia el servidor y establece una conexión MCP.

        async with MCPClient(params) as cliente:

            # PRIMERA OPERACIÓN: LISTTOOLS
            # Le pregunta al servidor qué herramientas tiene disponibles. En tu caso debería encontrar las cinco herramientas que has programado.

            print("== LISTTOOLS: herramientas de AgentCheck ==")

            herramientas = await cliente.list_tools()

            for tool in herramientas:
                print(f"- {tool.name}: {tool.description}")

            # SEGUNDA OPERACIÓN: CALLTOOL
            # Es como decirle al servidor: «Utiliza tu herramienta clasificar con estos datos». El cliente no clasifica por sí mismo. La función clasificar que ya tienes en servidor.py es la que realiza el trabajo.
           
            print("\n== CALLTOOL: clasificar solicitud 1 ==")

            resultado = await cliente.call_tool(
                "clasificar",
                {
                    "id": 1,
                    "tipo": "presupuesto",
                    "urgente": False
                }
            )

            for contenido in resultado.content:
                if hasattr(contenido, "text"):
                    print(contenido.text)

            if resultado.isError:
                print("La operación ha devuelto un error.")


# 4. Ejecutamos el programa
if __name__ == "__main__":
    asyncio.run(main())


'''''
Servidor MCP: servidor.py, ofrece funcionalidades.

Cliente MCP: cliente.py, solicita funcionalidades.

JSON: mensajes.json, almacena los datos.

ListTools: permite descubrir las herramientas disponibles.

CallTool: permite ejecutar una herramienta concreta.

stdio: es el medio por el que cliente y servidor se comunican en este ejercicio.

'''