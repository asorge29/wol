python3 -m venv .venv &
source .venv/bin/activate &
pip install -r requirements.txt &
nohup gunicorn -w 4 -b 0.0.0.0:5000 wol:app &