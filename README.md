# tech-interview

基于题目要求完成的最小 FastAPI 项目，包含：

- `POST /question` 接口
- 使用 `pydantic-ai` 的结构化输出
- 最小 retrieval 流程：embedding 召回 + rerank 精排
- OpenAI 兼容协议的豆包模型接入
- 无命中时的确定性兜底回复
- `pytest` 基础测试

## 环境要求

- Python 3.10+
- `uv`

## 初始化

```bash
cp .env.example .env
uv sync
```

## 启动服务

```bash
uv run uvicorn app.main:app --reload
```

服务启动后可访问：

- `GET /health`
- `POST /question`
- `GET /docs`

## 响应结构

`POST /question` 始终返回稳定的 JSON 结构：

```json
{
  "answer": "最终答案",
  "citations": ["doc1"],
  "reasoning": "推理说明",
  "confidence": "high"
}
```

字段说明：

- `answer`：最终回答
- `citations`：引用到的知识片段 `id`
- `reasoning`：简要说明答案依据
- `confidence`：`high | medium | low | none`

## 示例请求

```bash
curl -X POST http://127.0.0.1:8000/question \
  -H 'Content-Type: application/json' \
  -d '{
    "question": "公司的报销标准是什么？",
    "documents": [
      {"id": "doc1", "text": "差旅报销标准：住宿不超过500元/晚。"},
      {"id": "doc2", "text": "餐补标准：出差期间每天补贴80元。"}
    ]
  }'
```

## 当前实现说明

- 当前实现会先对输入 `documents` 做最小 retrieval：先用 SiliconFlow 的标准 `/embeddings` 接口做 embedding 召回，再用 `/rerank` 排序，最后只把筛出的文档交给 LLM。
- 当前实现直接使用 `pydantic-ai` 的 `Agent(..., output_type=QuestionResponse)` 约束模型输出结构。
- 模型通过 OpenAI-compatible `base_url + api_key + model_name` 接到豆包接口。
- 当知识片段与问题没有足够的关键信息重合时，服务会直接返回 `confidence=none` 的兜底回复，不依赖模型自行发挥。
- 未配置 `LLM_API_KEY`、`EMBEDDING_API_KEY` 或 `RERANK_API_KEY` 时，服务无法完成完整问答流程。

## 运行测试

```bash
uv run pytest -q
```

当前已包含多组基础测试，覆盖：

- 配置读取
- `/question` 接口返回结构化数据
- 无命中时的兜底响应
- retrieval 流程中的 embedding 召回与 rerank 顺序
