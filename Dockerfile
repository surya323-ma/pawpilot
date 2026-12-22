FROM python:3.11-slim
RUN apt-get update && apt-get install -y libgl1 libglib2.0-0 libosmesa6 && rm -rf /var/lib/apt/lists/*
ENV MUJOCO_GL=osmesa
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt streamlit==1.41.1
COPY . .
RUN python setup_check.py
CMD ["sh","-c","streamlit run web.py --server.port=${PORT:-8501} --server.address=0.0.0.0"]
