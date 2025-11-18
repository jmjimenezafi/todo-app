FROM python:3.10-slim

WORKDIR /todo-app

COPY requirements.txt /todo-app

RUN pip install -r requirements.txt 

COPY app.py /todo-app


EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]