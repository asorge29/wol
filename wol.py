from flask import Flask, send_file
from wakeonlan import send_magic_packet
from dotenv import load_dotenv
import os

load_dotenv()
mac = os.getenv('MAC')

app = Flask(__name__)

@app.route('/')
def index():
    return send_file('index.html')

@app.route('/wake', methods=['POST'])
def wake():
    if mac is None:
        raise ValueError('MAC address not found in environment variables')
    send_magic_packet(mac)
    return 'Magic packet sent'
    
if __name__ == '__main__':
    app.run(debug=True)