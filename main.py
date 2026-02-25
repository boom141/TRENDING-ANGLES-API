import requests, json
from flask import Flask
from flask_restful import Api, Resource, request
from flask_cors import CORS
from config import AppConfig
from constant import TREND_PROMPT, HOOK_PROMPT


app = Flask(__name__)
app.config['DEBUG'] = AppConfig.DEBUG
CORS(app)

def clean_json_string(raw_string):
    cleaned = raw_string.strip('`').lstrip("json").lstrip()
    cleaned = cleaned.encode('latin1', errors='ignore').decode('utf-8', errors='ignore')
    cleaned = cleaned.encode('utf-8').decode('unicode_escape')
    return cleaned


def open_ai_request(prompt):
        headers = {
            "Authorization": f"Bearer {AppConfig.HF_ACCESS_TOKEN}"
        }
        
        payload = {
            "messages": [
                {
                    "role": "user",
                    "content": f"{prompt}"
                }
            ],
            "model": "openai/gpt-oss-20b:groq"
        }
        
        response = requests.post(AppConfig.OPENAI_API, headers=headers, json=payload)
        result =  response.json()
        print(result)
        raw_content = result['choices'][0]['message']['content']
        raw_content = clean_json_string(raw_content)
        return json.loads(raw_content)

@app.route('/trends', methods=['GET'])
def trend_searcher():
    return open_ai_request(TREND_PROMPT)

@app.route('/hook/<headline>', methods=['GET'])
def hook_generator(headline):
    prompt = HOOK_PROMPT.replace("{{headline}}", headline)
    return open_ai_request(prompt)


@app.route('/', methods=['GET'])
def test():
    return {'message': 'API is working!'}, 200

if __name__ == '__main__':
    app.run(debug=AppConfig.DEBUG, host=AppConfig.HOST, port=AppConfig.PORT)
