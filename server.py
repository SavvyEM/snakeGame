import socket
import threading

scores_file = "C:\\Users\\cherk\\Documents\\snake\\scores.txt"
scores = []

def load_scores():
    try:
        with open(scores_file, "r", encoding="utf-8") as f:
            for line in f:
                name, score = line.strip().split(",")
                scores.append((name, int(score)))
        scores.sort(key=lambda x: -x[1])
    except FileNotFoundError:
        pass

def save_scores():
    with open(scores_file, "w", encoding="utf-8") as f:
        for name, score in scores:
            f.write(f"{name},{score}\n")

def udp_listener():
    udp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udp_sock.bind(("127.0.0.1", 12345))
    print("UDP-сервер запущен...")

    while True:
            data, addr = udp_sock.recvfrom(1024)
            decoded = data.decode("utf-8").strip()
            if "," in decoded:
                name, score_str = decoded.split(",", 1)
                try:
                    score = int(score_str)
                    name = name.strip()

                    if (name, score) not in scores:
                        scores.append((name, score))
                        scores.sort(key=lambda x: -x[1])
                        save_scores()
                        print(f"[INFO] Сохранён: {name}, {score}")
                    else:
                        print("[INFO] Такой результат уже существует, пропускаем.")

                except ValueError:
                    print("[ERROR] Неверный формат числа:", decoded)

def tcp_listener():
    tcp_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    tcp_sock.bind(("127.0.0.1", 23456))
    tcp_sock.listen(5)
    print("TCP-сервер запущен...")

    while True:
        conn, addr = tcp_sock.accept()
        with conn:
            place = ""
            table = ""
            for i, (name, score) in enumerate(scores, 1):
                table += f"{i}. {name} — {score} очков\n"
            conn.sendall(table.encode())

load_scores()
threading.Thread(target=udp_listener, daemon=True).start()
tcp_listener()
