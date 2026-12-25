# Bölüm 36: Root olmayan kullanıcıyla çalışan minimal Python imajı
FROM python:3.12-slim
RUN useradd --create-home --uid 10001 uygulama
WORKDIR /home/uygulama
COPY --chown=uygulama:uygulama app.py .
# Bundan sonraki komutlar ve uygulama root olmayan kullanıcıyla çalışır
USER uygulama
CMD ["python", "app.py"]
