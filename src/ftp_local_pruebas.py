"""Servidor FTP local minimo (solo biblioteca estandar) para practicar curl --ftp-pasv --ftp-create-dirs."""

import os
import socket
import threading

HOST = "0.0.0.0"
PORT = 2121
FTP_USER = "prueba_user"
FTP_PASS = "prueba_pass"
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "ftp_pruebas_root"))


def safe_join(root: str, cwd: str, target: str) -> str:
    rel = target if target.startswith("/") else os.path.join(cwd, target)
    parts = [p for p in rel.replace("\\", "/").split("/") if p and p not in (".", "..")]
    return os.path.join(root, *parts)


def handle_client(conn: socket.socket, addr):
    cwd = "/"
    user_ok = False
    authed = False
    pasv_sock = None

    def send(msg: str):
        conn.sendall((msg + "\r\n").encode("utf-8"))

    def open_pasv():
        nonlocal pasv_sock
        if pasv_sock:
            try:
                pasv_sock.close()
            except OSError:
                pass
        pasv_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        pasv_sock.bind(("0.0.0.0", 0))
        pasv_sock.listen(1)
        pasv_sock.settimeout(20)
        return pasv_sock.getsockname()[1]

    send("220 FTP Local Pruebas SO listo")
    try:
        f = conn.makefile("r", encoding="utf-8", errors="replace")
        for raw in f:
            line = raw.strip()
            if not line:
                continue
            parts = line.split(" ", 1)
            cmd = parts[0].upper()
            arg = parts[1] if len(parts) > 1 else ""

            if cmd == "USER":
                user_ok = (arg == FTP_USER)
                send("331 Usuario OK, ingrese clave" if user_ok else "530 Usuario incorrecto")
            elif cmd == "PASS":
                authed = user_ok and (arg == FTP_PASS)
                send("230 Login correcto" if authed else "530 Clave incorrecta")
            elif cmd == "QUIT":
                send("221 Adios")
                break
            elif not authed:
                send("530 Debe iniciar sesion primero")
            elif cmd == "SYST":
                send("215 UNIX Type: L8")
            elif cmd == "FEAT":
                send("211-Features:\r\n PASV\r\n EPSV\r\n UTF8\r\n211 End")
            elif cmd == "OPTS":
                send("200 OK")
            elif cmd == "TYPE":
                send("200 Type set to " + arg)
            elif cmd == "PWD":
                send(f'257 "{cwd}" is current directory')
            elif cmd == "CWD":
                target = safe_join(ROOT_DIR, cwd, arg)
                if os.path.isdir(target):
                    rel = os.path.relpath(target, ROOT_DIR).replace("\\", "/")
                    cwd = "/" if rel == "." else "/" + rel
                    send("250 Directorio cambiado a " + cwd)
                else:
                    send("550 Directorio no existe")
            elif cmd == "MKD":
                target = safe_join(ROOT_DIR, cwd, arg)
                os.makedirs(target, exist_ok=True)
                send(f'257 "{arg}" creado')
            elif cmd == "PASV":
                p = open_pasv()
                ip = conn.getsockname()[0]
                if ip == "0.0.0.0":
                    ip = "127.0.0.1"
                ip_parts = ip.split(".")
                send(f"227 Entering Passive Mode ({','.join(ip_parts)},{p // 256},{p % 256})")
            elif cmd == "EPSV":
                p = open_pasv()
                send(f"229 Entering Extended Passive Mode (|||{p}|)")
            elif cmd == "STOR":
                if not pasv_sock:
                    send("425 Use PASV/EPSV primero")
                    continue
                target = safe_join(ROOT_DIR, cwd, arg)
                os.makedirs(os.path.dirname(target), exist_ok=True)
                send("150 Listo para recibir archivo")
                data_conn, _ = pasv_sock.accept()
                total = 0
                with open(target, "wb") as out:
                    while True:
                        chunk = data_conn.recv(65536)
                        if not chunk:
                            break
                        out.write(chunk)
                        total += len(chunk)
                data_conn.close()
                pasv_sock.close()
                pasv_sock = None
                print(f"[SUBIDO] {target} ({total} bytes) desde {addr[0]}")
                send("226 Transferencia completa")
            elif cmd == "LIST":
                if not pasv_sock:
                    send("425 Use PASV/EPSV primero")
                    continue
                target = safe_join(ROOT_DIR, cwd, arg or ".")
                send("150 Listando directorio")
                data_conn, _ = pasv_sock.accept()
                if os.path.isdir(target):
                    entries = "\r\n".join(os.listdir(target)) + "\r\n"
                    data_conn.sendall(entries.encode("utf-8"))
                data_conn.close()
                pasv_sock.close()
                pasv_sock = None
                send("226 Listado completo")
            else:
                send("502 Comando no implementado: " + cmd)
    except Exception as exc:
        print(f"[ERR] {addr}: {exc}")
    finally:
        if pasv_sock:
            try:
                pasv_sock.close()
            except OSError:
                pass
        conn.close()


def main():
    os.makedirs(ROOT_DIR, exist_ok=True)
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((HOST, PORT))
    srv.listen(16)
    print(f"FTP local activo en puerto {PORT}")
    print(f"Usuario: {FTP_USER} | Clave: {FTP_PASS}")
    print(f"Carpeta raiz: {ROOT_DIR}")
    print("Desde VM VirtualBox (NAT): ftp://10.0.2.2:2121")
    print("Desde host local         : ftp://127.0.0.1:2121")
    while True:
        conn, addr = srv.accept()
        threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()


if __name__ == "__main__":
    main()
