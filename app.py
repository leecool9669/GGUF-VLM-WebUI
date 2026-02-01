# -*- coding: utf-8 -*-
"""
Qwen3-VL-30B-A3B-Instruct-GGUF WebUI
基于 Gradio 的可视化测试界面（前端展示，不加载实际模型）
"""
import gradio as gr
import os

def on_load_model(model_path, quant_type):
    """模拟加载模型（仅返回界面提示，不实际加载）"""
    if not model_path or not model_path.strip():
        return "请先选择或输入模型路径。", "模型未加载"
    return f"已选择模型路径：{model_path}\n量化类型：{quant_type}\n（演示模式：未实际加载模型）", "就绪"

def on_inference(image, prompt, model_status):
    """模拟视觉语言推理（仅返回占位结果）"""
    if model_status != "就绪":
        return "请先加载模型。", ""
    if not prompt or not prompt.strip():
        return "请输入提问内容。", ""
    # 演示模式：返回模拟结果
    out_text = f"[演示] 针对您的问题「{prompt[:50]}...」的模拟回复。实际使用需加载 GGUF 模型并调用推理接口。"
    return out_text, "推理完成"

# 构建界面
with gr.Blocks(title="Qwen3-VL-30B-A3B-Instruct-GGUF 测试") as demo:
    gr.Markdown("# Qwen3-VL-30B-A3B-Instruct-GGUF 可视化测试")
    gr.Markdown("支持选择模型路径与量化类型，上传图像并进行视觉语言问答（本界面为前端演示，不加载实际模型）。")

    with gr.Row():
        with gr.Column(scale=1):
            model_path = gr.Textbox(
                label="模型路径",
                placeholder="例如：./models/Qwen3-VL-30B-A3B-Instruct-Q4_K_M.gguf",
                value=""
            )
            quant_type = gr.Dropdown(
                choices=["Q4_K_M", "Q6_K", "Q8_0"],
                value="Q4_K_M",
                label="量化类型"
            )
            load_btn = gr.Button("加载模型", variant="primary")
        with gr.Column(scale=2):
            load_status = gr.Textbox(label="加载状态", interactive=False, value="未加载")
            load_log = gr.Textbox(label="日志", lines=3, interactive=False)

    load_btn.click(
        fn=on_load_model,
        inputs=[model_path, quant_type],
        outputs=[load_log, load_status]
    )

    gr.Markdown("---")
    gr.Markdown("### 视觉语言推理")
    with gr.Row():
        image_in = gr.Image(label="输入图像", type="filepath")
        with gr.Column():
            prompt_in = gr.Textbox(label="提问", placeholder="描述或提问图像内容...", lines=3)
            infer_btn = gr.Button("开始推理", variant="secondary")
    result_text = gr.Textbox(label="模型回复", lines=5, interactive=False)
    infer_status = gr.Textbox(label="推理状态", interactive=False, visible=False)

    infer_btn.click(
        fn=on_inference,
        inputs=[image_in, prompt_in, load_status],
        outputs=[result_text, infer_status]
    )

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=17960, theme=gr.themes.Soft())
