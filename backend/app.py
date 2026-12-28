

from functions import pipeline
import functions
import gradio as gr
from pydantic import BaseModel
import spaces
from spaces.zero import startup
import uvicorn

class Query(BaseModel):
    query:str

@spaces.GPU(duration=30)
def runpipeline(input):
    return str(functions.pipeline(input))

def get_input( payload:Query):
    return {"answer":runpipeline(payload.query)}

interface = gr.Interface(fn=runpipeline, inputs=gr.Textbox("Inputs"), outputs=gr.Textbox("outputs"))

startup()


app, _, _ = interface.launch(server_name="0.0.0.0", server_port=7860, ssr_mode=False, prevent_thread_lock=True)

app.add_api_route('/submit', get_input, methods=['POST'])
interface.block_thread()