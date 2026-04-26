from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

GROQ_API_KEY = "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"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/gemini', methods=['POST'])
def gemini():
    try:
        data = request.get_json()
        prompt = data.get('prompt', '').strip()
        
        if not prompt:
            return jsonify({'error': 'No prompt provided'}), 400

        url = "https://api.groq.com/openai/v1/chat/completions"
        
        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": "llama-3.3-70b-versatile",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }

        response = requests.post(url, headers=headers, json=payload, timeout=30)
        
        if response.status_code != 200:
            return jsonify({'error': f'API Error: {response.text}'}), response.status_code

        result = response.json()
        text = result['choices'][0]['message']['content']
        
        return jsonify({'reply': text})

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)