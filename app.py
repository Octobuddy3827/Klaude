from flask import Flask, render_template, request, jsonify, Response
from openai import OpenAI
import json

app = Flask(__name__)

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key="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"
)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    messages = data.get('messages', [])
    
    try:
        completion = client.chat.completions.create(
            model="minimaxai/minimax-m2.5",
            messages=messages,
            temperature=1,
            top_p=0.95,
            max_tokens=8192,
            stream=True
        )
        
        def generate():
            for chunk in completion:
                if not getattr(chunk, "choices", None):
                    continue
                if chunk.choices[0].delta.content is not None:
                    content = chunk.choices[0].delta.content
                    yield f"data: {json.dumps({'content': content})}\n\n"
            yield "data: [DONE]\n\n"
        
        return Response(generate(), mimetype='text/event-stream')
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False, port=5000, host='0.0.0.0')
