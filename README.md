# RAG-LangChain 知识问答系统

基于 LangChain 和 FAISS 的 RAG（检索增强生成）知识问答平台。

## 功能特点

-  基于 RAG 架构的知识检索
-  FAISS 向量数据库支持
-  FastAPI 提供 RESTful API
-  Jinja2 模板渲染前端界面
-  集成 LangChain 框架

## 参考资料

本项目基于《提问的智慧》的翻译版本作为参考文档来源：

- [提问的智慧（中文版）](https://github.com/ryanhanwu/How-To-Ask-Questions-The-Smart-Way)
- 原作者：Eric S. Raymond
- 中文翻译：Ryan Han Wu 及 contributors

## 环境要求

- Python 3.10+
- LangChain
- FastAPI
- FAISS
- Uvicorn

## 安装步骤

1. 克隆仓库
git clone https://github.com/yourusername/rag-langchain.git
cd rag-langchain

# 创建环境
conda create -n rag-langchain python=3.10
conda activate rag-langchain

# 安装依赖
pip install -r requirements.txt