"""
土木工程术语 → 文学比喻 转化器
使用 DeepSeek API 将专业术语转化为文科生也能听懂的生动比喻
"""

from openai import OpenAI
import gradio as gr

# ══════════════════════════════════════════════
# 配置 — 请将 API_KEY 替换为你的真实 Key
# ══════════════════════════════════════════════
API_KEY = "sk-3545c1e23c0047b68097d8ec4a7bda56"
API_BASE = "https://api.deepseek.com"
MODEL = "deepseek-chat"

SYSTEM_PROMPT = """你是一位擅长跨学科沟通的科普作家，专门将土木工程术语转化为生动形象的文学比喻。

要求：
1. 比喻必须准确传达术语的核心工程含义
2. 使用日常生活中的事物或自然现象做类比，让文科生一听就懂
3. 语言优美但不浮夸，控制在 150 字以内
4. 先给出比喻，再用一句话简要解释对应关系

输出格式：
【比喻】...
【解释】..."""

client = OpenAI(api_key=API_KEY, base_url=API_BASE)


# ══════════════════════════════════════════════
# 核心函数
# ══════════════════════════════════════════════
def translate_term(term: str) -> str:
    """调用 DeepSeek API，返回文学比喻"""
    if not term.strip():
        return "⚠️ 请输入一个土木工程术语"

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {
                    "role": "user",
                    "content": f"请将以下土木工程术语转化为一段生动形象的文学比喻，让文科生也能听懂：{term.strip()}",
                },
            ],
            temperature=0.9,
            max_tokens=600,
        )
        return response.choices[0].message.content

    except Exception as e:
        return f"❌ API 调用失败：{str(e)}"


# ══════════════════════════════════════════════
# Gradio 界面
# ══════════════════════════════════════════════
with gr.Blocks(title="土木术语 → 文学比喻") as demo:

    gr.Markdown(
        """
        ## 🏗️ 土木工程术语 · 文学比喻转化器
        输入一个土木工程专业术语，AI 会把它翻译成文科生也能听懂的生动比喻。
        """
    )

    with gr.Row():
        with gr.Column(scale=1):
            term_input = gr.Textbox(
                label="🔧 输入土木工程术语",
                placeholder="例如：框架结构、预应力、地基沉降、屈曲...",
                lines=2,
            )
            submit_btn = gr.Button("✨ 生成比喻", variant="primary", size="lg")

            gr.Examples(
                examples=[
                    ["框架结构"],
                    ["预应力"],
                    ["地基沉降"],
                    ["屈曲"],
                    ["土壤液化"],
                    ["悬索桥"],
                ],
                inputs=term_input,
                label="💡 试试这些例子",
            )

        with gr.Column(scale=1):
            output = gr.Textbox(
                label="📖 AI 文学比喻",
                placeholder="等待生成...",
                lines=10,
                interactive=False,
            )

    submit_btn.click(fn=translate_term, inputs=term_input, outputs=output)
    term_input.submit(fn=translate_term, inputs=term_input, outputs=output)

if __name__ == "__main__":
    demo.launch()
