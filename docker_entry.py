"""Запуск server.py внутри контейнера без правки самого server.py.

В контейнере сервер должен слушать 0.0.0.0, иначе проброшенный порт не достучится
до приложения. Проверки Host и Origin остаются прежними: браузер открывает
http://127.0.0.1:8775/, а Compose публикует порт только на 127.0.0.1 хоста.
"""
import server

_original_init = server.PortalServer.__init__


def _init(self, address, db, web):
    _original_init(self, ("0.0.0.0", address[1]), db, web)


server.PortalServer.__init__ = _init

if __name__ == "__main__":
    server.main()
