
import gradio as gr

with gr.Blocks() as demo:
    with gr.Tab("Step 1: 数据源采集"):
        url_input = gr.Textbox(label="输入URL")
        crawl_btn = gr.Button("采集")
        html_preview = gr.Textbox(label="HTML预览")

    with gr.Tab("Step 2: 特征提取与分类"):
        keyword_box = gr.Textbox(label="关键词")
        category_select = gr.Dropdown(label="分类")

    with gr.Tab("Step 3: Prompt 定制"):
        prompt_editor = gr.Textbox(label="Prompt内容", value='')

    with gr.Tab("Step 4: LLM 结构化输出"):
        llm_btn = gr.Button("生成")
        output_preview = gr.Textbox(label="输出预览")

    with gr.Tab("Step 5: 导出与检索"):
        export_btn = gr.Button("导出")

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860, share=True)