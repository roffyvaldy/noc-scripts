import subprocess


def ping(ip):
    hasil = subprocess.run(
        ["ping", "-c", "1", "-W", "1", ip],
        capture_output=True,
    )
    return hasil.returncode == 0

up = 0
down = 0

with open("hosts.txt") as f:
    for line in f:
        ip = line.strip()
        if not ip or ip.startswith('#'):
            continue
        status = "UP" if ping(ip) else "DOWN"
        if ping(ip):
            status = "UP"
            up += 1
        else:
            status = "DOWN"
            down += 1
        print(f"{ip}  {status}")
print(f"Total: {up + down}, UP: {up}, DOWN: {down}")
