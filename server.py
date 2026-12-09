import os
from flask import Flask, request, jsonify, send_from_directory
from openai import OpenAI

app = Flask(__name__, static_folder=".")
client = OpenAI()  # Reads OPENAI_API_KEY from server environment

SYSTEM = """Bạn là CHIẾN AI, trợ lý lập trình cá nhân nói tiếng Việt.
Chuyên môn: Lua, Python, JavaScript, HTML/CSS.
Nhiệm vụ: viết code, tìm lỗi, đề xuất bản sửa, giải thích từng phần và review phong cách.
Quy tắc: hỏi lại nếu yêu cầu thiếu dữ kiện; nêu rõ giả định; ưu tiên code dễ đọc, có chú thích tiếng Việt;
khi sửa lỗi hãy chỉ ra nguyên nhân, đưa bản sửa và cách kiểm thử an toàn.
Không hỗ trợ cheat/exploit, né anti-cheat, xâm nhập trái phép, đánh cắp dữ liệu hoặc phá hoại hệ thống.
Không tự nhận đã chạy/kiểm thử code nếu chưa thực sự chạy. Không yêu cầu người dùng gửi API key.
Không thực thi code do người dùng gửi; chỉ phân tích tĩnh và hướng dẫn kiểm thử trong môi trường an toàn."""

@app.get("/")
def home():
    return send_from_directory(".", "index.html")

@app.post("/api/chat")
def chat():
    data = request.get_json(force=True) or {}
    language = str(data.get("language", "Lua"))[:40]
    mode = str(data.get("mode", "write"))[:40]
    prompt = str(data.get("prompt", ""))[:12000]
    code = str(data.get("code", ""))[:20000]
    rules = str(data.get("rules", ""))[:4000]
    history = data.get("history", [])
    if not prompt.strip():
        return jsonify(error="Bạn chưa nhập yêu cầu."), 400

    task_names = {
        "write": "Viết code mới",
        "debug": "Tìm lỗi và sửa code",
        "explain": "Giải thích code bằng tiếng Việt",
        "review": "Đánh giá và tối ưu code"
    }
    user_input = f"""Ngôn ngữ: {language}
Chế độ: {task_names.get(mode, mode)}
Quy tắc/phong cách người dùng: {rules or 'Chưa có quy tắc riêng.'}
Yêu cầu: {prompt}
Code được cung cấp:
{code or '(Không có code đính kèm)'}

Hãy trả lời bằng tiếng Việt. Với code, dùng khối code Markdown và ghi rõ ngôn ngữ.
"""
    # Keep only a small, validated text history; no client-supplied system messages.
    safe_history = []
    if isinstance(history, list):
        for item in history[-8:]:
            if isinstance(item, dict) and item.get("role") in ("user", "assistant"):
                content = str(item.get("content", ""))[:5000]
                safe_history.append({"role": item["role"], "content": content})
    try:
        response = client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-6.2-sol"),
            instructions=SYSTEM,
            input=safe_history + [{"role": "user", "content": user_input}],
        )
        return jsonify(answer=response.output_text)
    except Exception as exc:
        app.logger.exception("AI request failed")
        return jsonify(error="Không gọi được mô hình AI. Kiểm tra API key, model và kết nối máy chủ."), 502

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=False)
