from flask import Flask, request, jsonify
from openai import OpenAI

app = Flask(__name__)
client = OpenAI(api_key="xxxxxxxxxxxxxxxxxxxxxxxx")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question")

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": question}]
    )

    return jsonify({
        "answer": response.choices[0].message.content
    })

@app.route("/")
def index():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>ChatGPT Web Interface</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 20px; }
            #chat { border: 1px solid #ccc; padding: 10px; height: 300px; overflow-y: scroll; margin-bottom: 10px; }
            input { width: 80%; padding: 5px; }
            button { padding: 5px 10px; }
        </style>
    </head>
    <body>
        <h1>Chat with GPT</h1>
        <div id="chat"></div>
        <input type="text" id="question" placeholder="Ask a question..." onkeypress="handleKeyPress(event)">
        <button onclick="askQuestion()">Send</button>
        <script>
            function handleKeyPress(event) {
                if (event.key === 'Enter') {
                    askQuestion();
                }
            }
            function askQuestion() {
                const questionInput = document.getElementById('question');
                const question = questionInput.value.trim();
                if (!question) return;
                const chat = document.getElementById('chat');
                chat.innerHTML += '<p><strong>You:</strong> ' + question + '</p>';
                questionInput.value = '';
                fetch('/ask', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({question: question})
                })
                .then(response => response.json())
                .then(data => {
                    chat.innerHTML += '<p><strong>ChatGPT:</strong> ' + data.answer + '</p>';
                    chat.scrollTop = chat.scrollHeight;
                })
                .catch(error => {
                    chat.innerHTML += '<p><strong>Error:</strong> ' + error.message + '</p>';
                });
            }
        </script>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
