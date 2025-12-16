***Open the MCP insepector UI from the project folder:***
step1 do the nvm installation:
***stpe2: follow the below steps to launch the inspector ur to test the mcp calls***

navigate to the folder path
mkdir calc-mcp
cd C:\SrinivasMuppu\GenerativeAI\Practivals\calc-mcp
uv init .
.venv\Scripts\activate
uv add "mcp[cli]" httpx
mcp dev calc.py

it will open inspector ui page ![alt text](image-1.png)