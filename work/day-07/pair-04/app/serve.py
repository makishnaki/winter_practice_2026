# Запуск из папки day-07:  py serve.py
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

os.chdir(os.path.dirname(os.path.abspath(__file__)))


class Handler(SimpleHTTPRequestHandler):
    # Правильные типы файлов, что бы ни было записано в реестре Windows
    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        '.js': 'text/javascript',
        '.mjs': 'text/javascript',
        '.wasm': 'application/wasm',
    }

    def send_head(self):
        # Всегда отдаём файл целиком (200), чтобы браузер не брал старый тип из кэша
        del self.headers['If-Modified-Since']
        return super().send_head()

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()


print('Открой http://127.0.0.1:8000/my/   (остановить: Ctrl+C)')
ThreadingHTTPServer(('127.0.0.1', 8000), Handler).serve_forever()
