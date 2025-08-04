from flask import Flask, jsonify, request
from flask_cors import CORS

# Initialize the Flask application
app = Flask(__name__)

# Allow cross-origin requests from the front-end
# For local development, you can allow all origins
CORS(app)

# This list will act as our temporary database for messages.
# Messages will be lost when the server restarts.
messages = []

@app.route('/messages', methods=['GET'])
def get_messages():
    """
    This endpoint returns all chat messages as a JSON array.
    The front-end will call this route to retrieve the latest messages.
    """
    return jsonify(messages)

@app.route('/messages', methods=['POST'])
def send_message():
    """
    This endpoint receives a new message from the front-end.
    It expects a JSON payload with 'username' and 'text' keys.
    """
    try:
        # Get the JSON data from the request body
        new_message = request.get_json()

        # Validate that the message has the required fields
        if not new_message or 'username' not in new_message or 'text' not in new_message:
            return jsonify({'error': 'Invalid message format'}), 400

        # Add the new message to our list
        messages.append(new_message)
        
        # Return a success response
        return jsonify({'status': 'Message received'}), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Run the Flask app on localhost, port 5000.
    # The debug=True flag allows for automatic reloading on code changes.
    app.run(debug=True, port=5000)
