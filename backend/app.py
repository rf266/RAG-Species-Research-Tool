
from fastapi import FastAPI
from functions import pipeline
from fastapi.middleware.cors import CORSMiddleware
import functions
import gradio as gr
from pydantic import BaseModel
import spaces
from spaces.zero import startup
app = FastAPI()

class Query(BaseModel):
    query:str


app.add_middleware(
    CORSMiddleware, allow_origins=['https://rag-species-research-tool.vercel.app', 'https://rag-species-research-tool-qq4q9t14u-rifah-fatimas-projects.vercel.app'], allow_headers=["*"], allow_methods=["POST"]
)

@app.post('/submit')
def get_input( payload:Query):
    return {"answer":str(functions.pipeline(payload.query))}

@spaces.GPU(duration=30)
def gradio_func(input):
    return "gradio app"

interface = gr.Interface(fn=gradio_func, inputs=gr.Textbox("Inputs"), outputs=gr.Textbox("outputs"))

app = gr.mount_gradio_app(app, interface, path="/gradio")

startup()

app.launch()