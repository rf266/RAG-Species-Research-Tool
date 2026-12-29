# RAG Powered Species Conservation Research Tool 

This system aims to provide researchers with the ability to develop a preliminary understanding of species conservation techniques using a RAG pipeline backed by a corpus of 100+ research articles and agency/government department brochures on species research conservation. 

Deployed link: https://rag-species-research-tool.vercel.app/

## Tech Stack

- LlamaCloud + LlamaIndex RAG pipeline (including Groq and HuggingFace local and API integrations)
- Pickle used for nodes/embeddings/document saving
- GPU utilisation on Colab and LightningAI during semantic chunking and embedding iterations + Kaggle where limits finished
- Pinecone vector DB integration
- Arxiv data extraction
- Model quantization through Transfomers
- Vue.js frontend, deployed on Vercel 
- Marked.js for Markdown-HTML conversion
- HuggingFace-Gradio Space for backend deployment


*AI tools were also used for debugging/ideation, pathway illustration, guidance, strategies, UI assistance, analysing issues with code, recommendations, corrections, deployment code assistance etc. This was especially helpful as a knowledgeable assistant to help with a full-scale RAG project of this size, integral in filling gaps in technical understanding.*


## Data Sourcing 
Research papers were found from online, with regards to research on species extinction. Arxiv was used as a primary resource due to its ability to allow mass paper download, proving convenient in creating a knowledge base. Other platforms were attempted such as OpenAlex, CORE, PubMed and Europe PMC, however, it was not feasible to mass-download these papers at once, considering the large scale required. Arxiv mainly focuses on technical exploration, hence the nature of its downloaded papers are based on the technological aspect of species extinction research and prevention, which caused me to pivot the true nature of the RAG pipeline to allow researchers to look into technical strategies they may use. Additionally, individual papers/brochures/documents were researched into on the internet, with many of these added to the corpus. In total, around 150-160+ papers were downloaded. 

## Data Preprocessing
- The data was ingested using LlamaParse for further processing. 
- For the final version, Kaggle was used for its GPU. In previous iterations, Colab and LightningAI were also used. 

## RAG Optimization Techniques Used

- Semantic chunking in order to split by topic. This is especially important in this context since cut off sentences could affect retrieval in context. 

- Keyword extraction and question/answer extraction during metadata extraction to append extra information for retrieval. In this scientific context, it is important to identify key species/techniques that can assist in relevant answers.

- Initially, the pipeline only involved dense embeddings, however, I decided to move to hybrid embeddings, as the presence of dense + sparse embeddings strikes a balance between key words, which are necessary for exact scientific term locations and semantic meanings which would be useful in providing mid to low confidence answers. 

- MetadataFilter was used to filter out chunks characterized as 'paper_body', avoiding chunks which are part of the bibliography of papers, which was seen in earlier versions (below). This was then appended to each chunk. 

- SentenceTransformerRerank during postprocessing to rerank the top 7 chunks obtained from 20 selected from the vector DB. 

- Query rewriting/expansion to add additional requirements to user entered keywords. This ensured that the LLM recieves specific goals regarding the target query whilst strictly adhering to the contents of the vector DB, and showing confidence levels. 

## Models Used
- *BAAI/bge-small-en-v1.5* - Semantic Splitter

- *Qwen/Qwen2.5-3B-Instruct* - Metadata Extraction

- *prithivida/Splade_PP_en_v1* - Sparse Embeddings 

-  */baai/bge-m3* - Dense Embeddings

- *openai/gpt-oss-120b* - Query Rewriting

- *cross-encoder/ms-marco-MiniLM-L4-v2* - SentenceTransformer Reranking

## Significant Problems Faced 
- One problem faced was the RAG pipeline returning chunks, which, apon inspection, were taken from the documents' reference/bibliography page. Due to the titles of the works in the bibliography, the model understood these as to be part of answering the query, due to the cosine similarity between the query and the words in the references. This provided false context for answers, which were based on the model's interpretation and knowledge rather than solely what the corpus says. After research/AI, I found that rechunking the entire corpus was the best action, where the chunks would be classified as either reference/bibliography or paper_body. I also took this opportunity to employ hybrid embeddings, which would be useful as in a scientific context, both semantic meaning and specific keywords are essential in correctly formulating an answer. 

- Another issue faced was being able to locate a suitable deployment platform for both the frontend and backend. Upon research with AI, I found that for the backend, platforms like Vercel are not suited due to it being serverless, and downloading the locally accessed models each time would not be efficient. Furthermore, certain free-tier limits do not have enough RAM in place to operate these local models. I eventually landed on deploying the backend on a HF-Gradio Space, where I learnt, through AI, to tweak the backend from an initial FastAPI application, to a Gradio mounted system which creates a dummy frontend to operate a backend with one exposed POST endpoint. I found that since the space is Gradio-native, it is necessary to launch in the perspective of Gradio rather than through FastAPI, learning that it is best to remove the FastAPI approach, ensuring the server runs continuously. After several attempts to sync the backend directory with HF through Git CLI (with gitignored file deletions), I landed on using the GUI to copy each commit onto the file. 

## Evaluation

- The topic itself is a little bit obscure, given the wide scope. I had initially decided on looking into species conservation. I saw that Arxiv's downloadable API tool was quite useful to mass-download papers to build the corpus, but due its technical research backing, I shifted my focus to technological approaches to conservation. This may not be as conventional, which would target a specific audience. 

- Parsing the papers on Llamaparse intended to take information from charts to allow greater information detail. However it is unclear as to whether this was successful. 

- Whilst testing the pipeline, the nodal similarity score generally spanned around 0.5-0.6 in midstage development, prior to some RAG techniques being included. This again could be attributed to the niche nature of the topic as well as the relevance of the papers used in the corpus. Since they were mass downloaded as well as randomly selected online, I was not able to read through each of them to confirm the contents in them. After reranking was added, the scores were not understandable as they do not work in the same way. 

- The backend runs on a ZeroGPU on the HF Space as a result of the free tier. By subscribing to a Pro plan, I would be able to use a CPU, since the ZeroGPU is based on availability. Additionally, this could be taken to other services' paid plans since this approach involved the removal of the FastAPI approach. 

- Additional RAG optimization techniques such as entity extraction could compliment keyword extraction, and this would more closely link with species information. This was removed due to computational limitations. 

- Paper metadata usage relied on what was already present with the papers themselves, and this was used for each corresponding chunk's metadata. Some slips in aspects like titles would affect citation clarity. 

- The designing process of the pipeline was quite time taking and inefficient, due to the presence of 9000+ nodes. The extraction techniques applied took quite some time due to running on local models, despite quantization and working on online GPUs due to local computation limitations. Paid APIs with high rate limits would perhaps speed up the developmental process. 

- A shift to a more evidence rich area of research would provide more robust data, allowing for greater visual interactivity with features such as charts on the UI. 

## Sources (non exhaustive)

Arxiv docs
OpenAlex/CORE/PubMed/Europe PMC etc docs
LLamaIndex framework/Llamaparse docs
OpenAI docs
Gemini API docs
HuggingFace models
OpenRouter docs
Requests docs
HuggingFace docs
Pinecone docs
Vue.js docs
Marked docs (js library to parse markdown LLM response)
Various pages on W3 schools and GeeksForGeeks - Vue and CSS

- Papers/documents from various online sources including government/research organisations


- https://www.llamaindex.ai/blog/pdf-parsing-llamaparse - Documentation parsing


- https://medium.com/kx-systems/rag-llamaparse-advanced-pdf-parsing-for-retrieval-c393ab29891b - Llamaindex parsing


- https://llamaindexxx.readthedocs.io/en/latest/api/llama_index.core.node_parser.SemanticSplitterNodeParser.html - Semantic Splitter


- https://github.com/orgs/community/discussions/118713 - Keras and TF dependency error


- https://www.youtube.com/watch?v=yzPQaNhuVGU - RAG and LLamaindex


- https://huggingface.co/docs/transformers/en/quantization/bitsandbytes - Model quantization


- https://developers.llamaindex.ai/python/framework-api-reference/llms/huggingface/ - HF 


- https://stackoverflow.com/questions/58608425/how-to-append-new-data-to-pickle-file-using-python - Pickle


- https://stackoverflow.com/questions/2104080/how-do-i-check-file-size-in-python - file sizes;


- https://www.youtube.com/watch?v=zwvUAh91itA - Vue 


- https://medium.com/@myscale/advanced-rag-optimization-smarter-queries-superior-insights-d020a66a8fac - Query optimization stratgies


- https://shweta-lodha.medium.com/using-pinecone-with-openai-and-llamaindex-a-complete-solution-c596d0963e3d - basic strategies


- https://medium.com/@visrow/rag-pipeline-best-practices-10-critical-engineering-decisions-for-production-systems-937a6f8d141c - RAG optimization strategies


- https://medium.com/hackernoon/front-end-refactored-components-with-vue-907a08a3630 - Vue components


- https://www.reddit.com/r/vuejs/comments/1eg27rm/how_to_change_background_color_for_the_whole/ - Vue styling


- https://stackoverflow.com/questions/69287834/search-bar-vue-js - Search bar in Vue


- https://www.geeksforgeeks.org/python/introduction-to-fastapi/ - Fastapi


- https://medium.com/@abheshith7/mastering-reranking-in-rag-from-basic-retrieval-to-advanced-methods-db297530361a  - Reranking


- https://medium.com/@visrow/rag-pipeline-best-practices-10-critical-engineering-decisions-for-production-systems-937a6f8d141c - RAG strategies


 - https://kajetan.io/articles/search-bar-vue -navigation Vue


 - https://www.youtube.com/watch?v=LW-cQN0_1R4&t=52s 


 - https://stackoverflow.com/questions/77444025/how-can-i-manage-vue-routes-inside-fastapi


-  https://www.youtube.com/watch?v=7UKOCrUjAY8


- https://www.youtube.com/watch?v=YLFOynY72sE


- https://blog.openreplay.com/how-to-parse-and-render-markdown-in-vuejs/


- https://pip.pypa.io/en/stable/reference/requirements-file-format/


- https://render.com/docs/deploy-fastapi


- https://render.com/docs/language-support


- https://github.com/ruslanmv/How-to-Sync-Hugging-Face-Spaces-with-a-GitHub-Repository


- https://huggingface.co/docs/hub/security-tokens#user-access-tokens


- https://www.youtube.com/watch?v=GG_TuOeVTH0


- https://git-scm.com/cheat-sheet

- https://docs.github.com/en/get-started/using-git/splitting-a-subfolder-out-into-a-new-repository