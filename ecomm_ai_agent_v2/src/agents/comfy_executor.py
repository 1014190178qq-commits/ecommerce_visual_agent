class ComfyExecutor:
    def __init__(self, config):
        self.config = config['agents']['comfy_executor']

    def dispatch(self, workflow):
        # 模拟 API 请求
        return {"status": "success", "image_id": "gen_8892"}
