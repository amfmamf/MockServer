from fastapi import FastAPI
from pydantic import BaseModel

class User(BaseModel):
    version: int
    firuid: str

class MessageInput(User):
    userInput: str
    conversationID: str
    cacheToken: str

class MessageOutput(BaseModel):
    version: int
    type: str
    code: int
    message: str | None = None
    toolCalls: str
    call_id: str | None = None

app = FastAPI()

@app.post("/newconversation")
async def new_conversation():
    pass

@app.post("/newmessage")
async def new_message(input: MessageInput) -> MessageOutput:
    message: str = input.userInput
    testOutput: MessageOutput = MessageOutput(version=2, type="message", code=0, message=message, toolCalls="")
    return testOutput

@app.post("/processtools")
async def process_tools():
    pass

@app.post("/totalcalls")
async def total_calls(user: User) -> User:
    return user

@app.post("/reloadconversation")
async def reload_conversation():
    pass