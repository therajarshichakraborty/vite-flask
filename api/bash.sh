python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
docker compose up -d

export FLASK_APP=wsgi.py        # Windows: set FLASK_APP=wsgi.py
flask db init
flask db migrate -m "create users table"
flask db upgrade

flask run --debug