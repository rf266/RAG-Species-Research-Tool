
from fastapi import FastAPI
from functions import pipeline
from fastapi.middleware.cors import CORSMiddleware
import functions
import gradio as gr
from pydantic import BaseModel
import spaces
from spaces.zero import startup
import uvicorn
app = FastAPI()

class Query(BaseModel):
    query:str


app.add_middleware(
    CORSMiddleware, allow_origins=['https://rag-species-research-tool.vercel.app', 'https://rag-species-research-tool-qq4q9t14u-rifah-fatimas-projects.vercel.app'], allow_headers=["*"], allow_methods=["POST"]
)


@spaces.GPU(duration=30)
def pipeline(input):
    return str(functions.pipeline(input.query))

def get_input( payload:Query):
    return {"answer":pipeline(payload)}

interface = gr.Interface(fn=pipeline, inputs=gr.Textbox("Inputs"), outputs=gr.Textbox("outputs"))

startup()


app, _, _ = interface.launch(server_name="0.0.0.0", server_port=7860, prevent_thread_lock=True)

app.add_api_route('/submit', get_input, methods=['POST'])
interface.block_thread()