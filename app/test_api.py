
import nest_asyncio
import uvicorn
from pyngrok import ngrok

nest_asyncio.apply()

port = 8000

# IMPORTANT: start uvicorn server in background-safe way
config = uvicorn.Config("main:app", host="0.0.0.0", port=port, log_level="info")
server = uvicorn.Server(config)

# start server in background thread-like mode
import threading

def run_server():
    server.run()

threading.Thread(target=run_server).start()

# give server time to start
import time
time.sleep(3)

# now start ngrok
public_url = ngrok.connect(port)
print("PUBLIC URL:", public_url)
