# 错误1
ImportError: partition_md() is not available because one or more dependencies are not installed. Use: pip install "unstructured[md]" (including quotes) to install the required dependencies
解析.md文件时unstructured库缺少对应的依赖包
安装unstructured[md]包
已解决
# 错误2
ImportError: Could not import faiss python package. Please install it with `pip install faiss-gpu` (for CUDA supported GPU) or `pip install faiss-cpu` (depending on Python version).
但是我已经安装了faiss-gpu
ImportError: numpy.core.multiarray failed to import
numpy和faiss-gpu版本兼容问题
已解决
# 错误3
ModuleNotFoundError: No module named 'langchain.chains'
安装langchain—classic，在langchain_classic包里导入
已解决
# 错误4
OSError: Qwen/Qwen2.5-1.8B-Instruct is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
好像是镜像源里没有1.8B的，换了1.5B可以了
# 错误5
AttributeError: 'Qwen2ForCausalLM' object has no attribute 'set_submodule'. Did you mean: 'get_submodule'?
因为我用了bitsandbytes量化，和模型不兼容，改用了transformers原生4bit量化
未解决
# 错误6
TypeError: unhashable type: 'dict'
templates.TemplateResponse("ask.html", {"request": request})使用了旧版本fastapi写法
新版本FastAPI >= 0.108.0要使用request和name参数
return templates.TemplateResponse(
        request=request,           # 新版本必须
        name="ask.html",           # 新版本必须
        context={"request": request, "extra_data": "value"}
    )
已解决