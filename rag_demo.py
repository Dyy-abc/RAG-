from langchain_community.document_loaders import DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.llms import HuggingFacePipeline
from langchain_classic.chains import RetrievalQA
from langchain_classic.prompts import PromptTemplate
from transformers import pipeline,AutoTokenizer, AutoModelForCausalLM,BitsAndBytesConfig
import torch


#---加载文档
loader=DirectoryLoader("/home/ubuntu/rag-langchain/How-To-Ask-Questions-The-Smart-Way", glob="**/*.md")
docs=loader.load()
print("1ok")

#---文本切块
text_splitters=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
split_docs=text_splitters.split_documents(docs)
print("2ok")

#---创建嵌入模型
embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2",
    model_kwargs={'device': 'cuda'},
    encode_kwargs={'normalize_embeddings': True}
)
print("3ok")

#---生成向量，存入向量库
vectorstore=FAISS.from_documents(split_docs,embeddings)
vectorstore.save_local("faiss_index")
print("4ok")

# #---测试
# question="What is the smart way to ask questions?"
# docs=vectorstore.similarity_search(question, k=3)
# for i, doc in enumerate(docs):
#     print(f"Document {i+1}:{doc.page_content}\n")


#---加载大模型

model_id="Qwen/Qwen2.5-1.5B-Instruct"
#加载分词器
tokenizer=AutoTokenizer.from_pretrained(model_id) 
#加载模型    
model=AutoModelForCausalLM.from_pretrained(           
    model_id,  
    dtype=torch.float16,
    device_map="auto",
    trust_remote_code=True,
    # #4bit量化配置
    # load_in_4bit=True,
    # bnb_4bit_use_double_quant=True,
    # bnb_4bit_quant_type="nf4",
    # bnb_4bit_compute_dtype=torch.float16
)
#---创建生成管道
pipe=pipeline(
    "text-generation",
    model=model,
    tokenizer=tokenizer,
    max_new_tokens=512,
    #温度：控制随机成都，值越高生成的文本越随机，值越低生成的文本越确定
    temperature=0.8,
    #在概率最高的top_p个词中进行采样，值越小生成的文本越确定，值越大生成的文本越随机
    top_p=0.9,
    device_map="auto",
    #是否采用采样，默认为False，生成文本时会选择概率最高的词作为输出，如果设置为True，则会根据概率分布随机选择词作为输出
    do_sample=True
)
#包装成llm
llm=HuggingFacePipeline(pipeline=pipe)
print("5ok")

#---设计prompt模板
prompt_template="""根据以下上下文回答问题，不要编造：
上下文：
{context}
问题：
{question}
回答："""
prompt=PromptTemplate(template=prompt_template, 
    input_variables=["context", "question"])

#---创建检索问答链
qa_chain=RetrievalQA.from_chain_type(llm=llm,
    retriever=vectorstore.as_retriever(search_kwargs={"k":4}),
    chain_type="stuff",
    return_source_documents=True,
    chain_type_kwargs={"prompt": prompt})

# #--测试
# query="你的问题是什么？"
# result=qa_chain(query)
# print("回答：", result["result"])
# print("相关文档：")
# for i, doc in enumerate(result["source_documents"]):
#     print(f"Document {i+1}:{doc.page_content}\n")


