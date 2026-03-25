from fastapi import FastAPI,Request
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import uvicorn
from rag_demo import qa_chain

app = FastAPI(title="RAG知识问答平台", version="1.0")

#配置模板目录
templates = Jinja2Templates(directory="chat/templates")

#定义请求和响应格式
class QueryRequest(BaseModel):
    question: str

class QueryResponse(BaseModel):
    answer: str
    sources: list

@app.get("/")
async def get_ask_page(request: Request):
    #return {"message": "欢迎来到RAG知识问答平台！请使用POST /ask接口提交问题。"}
    return templates.TemplateResponse(
        request=request,
        name="ask.html",
        context={"request": request}
    )

#定义问答接口
@app.post("/ask", response_model=QueryResponse)
async def ask_question(request: QueryRequest):
    result=qa_chain.invoke({"query": request.question})
    #result = qa_chain({"query": request.question})
    sources = [doc.page_content for doc in result['source_documents']]
    return QueryResponse(answer=result['result'], sources=sources)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)