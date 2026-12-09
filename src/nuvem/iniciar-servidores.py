import os
import shlex
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

THIS_FILE = Path(__file__)
THIS_DIRECTORY = THIS_FILE.parent
WEB_IFACE = THIS_DIRECTORY / "interface-web"
MQTT_RECEPTOR = THIS_DIRECTORY / "receptor-mqtt"
NODE_RED_FLOW = MQTT_RECEPTOR / "node-red.json"
MOSQUITTO_CONF = MQTT_RECEPTOR / "mosquitto.conf"


def spawn_process(tag: str, exe_name: str, args: list[Any]) -> subprocess.Popen:
    exe = shutil.which(exe_name)
    if exe is None:
        print("Executável", exe_name, "não foi encontrado.")
        raise FileNotFoundError
    cmd = [exe] + args
    cmd = [str(x) for x in cmd]
    print(tag, ":", shlex.join(cmd))
    return subprocess.Popen(cmd)


def main():
    os.chdir(WEB_IFACE)

    for f in [
        THIS_DIRECTORY,
        WEB_IFACE,
        MQTT_RECEPTOR,
        NODE_RED_FLOW,
        MOSQUITTO_CONF,
        WEB_IFACE,
    ]:
        if not f.exists():
            sys.exit(f"Error: missing file: {f.absolute()}")
    if "reset" in sys.argv:
        spawn_process(
            "RESET", "uv", shlex.split("run seed-db --baloes 1 --readings 0 --force")
        ).wait()

    children: list[subprocess.Popen] = []

    try:
        mqtt = spawn_process("MQTT", "mosquitto", ["-c", MOSQUITTO_CONF, "-v"])
        children.append(mqtt)
        time.sleep(5)

        node_red = spawn_process("NODE-RED", "node-red", [NODE_RED_FLOW])
        children.append(node_red)
        time.sleep(5)

        web_server = spawn_process("WEB-SERVER", "uv", ["run", "interface-web"])
        children.append(web_server)

        while 1:
            time.sleep(1)
    except (KeyboardInterrupt, FileNotFoundError):
        print("Encerrando processos...")
        time.sleep(2)
        for p in children:
            if p.poll() is not None:
                p.send_signal(signal.SIGINT)
        start = time.perf_counter()
        while (
            any(p.poll() is not None for p in children)
            and time.perf_counter() - start < 8
        ):
            time.sleep(0.5)
        for p in children:
            if p.poll() is not None:
                print("Encerrando", p.args, "à força.")
                p.kill()


if __name__ == "__main__":
    main()
