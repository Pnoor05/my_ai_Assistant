import argparse
from core.assistant import Assistant
from fastapi import FastAPI
import uvicorn

def cli_main():
    """Command Line Interface"""
    print("🧠 Project Assistant (CLI Mode)")
    assistant = Assistant()
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
            if user_input.lower() in ["exit", "quit"]:
                break
                
            response = assistant.handle_command(user_input)
            print("Assistant:", response)
            
        except KeyboardInterrupt:
            print("\n🛑 Session ended")
            break

def web_main():
    """Web Interface"""
    app = FastAPI()
    assistant = Assistant()
    
    @app.get("/chat")
    async def chat(prompt: str):
        return {"response": assistant.handle_command(prompt)}
    
    uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--web", action="store_true", help="Start web server")
    args = parser.parse_args()
    
    if args.web:
        web_main()
    else:
        cli_main()