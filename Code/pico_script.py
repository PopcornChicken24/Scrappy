import machine
import time
import json

# ── Config ────────────────────────────────────────────────────────────────────

UART_ID        = 1
TX_PIN         = 4
RX_PIN         = 5
BAUD_RATE      = 921600
DETECT_TIMEOUT = 500
LED_FLASH_MS   = 100
BOOT_TIMEOUT   = 5000

CLASSES = [
    "Background",
    "Soda Can",
    "Printed Support",
    "Paper Ball",
    "Cardboard",
    "Bar Wrapper",
    "TP Roll",
    "Gray Bag",
    "Cheeto Bag",
    "Butter Box",
    "Water Bottle",
]

IGNORED_CLASSES = {"Background", "Cardboard", "Printed Support"}

# ── Hardware ──────────────────────────────────────────────────────────────────

uart = machine.UART(
    UART_ID,
    baudrate=BAUD_RATE,
    tx=machine.Pin(TX_PIN),
    rx=machine.Pin(RX_PIN),
    bits=8, parity=None, stop=1,
    rxbuf=2048
)

led        = machine.Pin(25, machine.Pin.OUT)
signal_pin = machine.Pin(21, machine.Pin.OUT)

# ── State ─────────────────────────────────────────────────────────────────────

buf            = b""
last_detect_ms = 0
last_led_ms    = 0
led_state      = False

# ── Helpers ───────────────────────────────────────────────────────────────────

def send_command(cmd):
    uart.write((cmd.strip() + "\r\n").encode())


def parse_line(line):
    line = line.strip()
    if not line or not line.startswith("{"):
        return None
    try:
        msg = json.loads(line)
        return msg.get("name"), msg.get("code", -1), msg.get("data", {})
    except Exception:
        return None


def boot_check():
    print("[boot] Checking Grove UART connection...")

    time.sleep_ms(100)
    while uart.any():
        uart.read(uart.any())

    send_command("AT+INVOKE=-1,0,1")

    start = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), start) < BOOT_TIMEOUT:
        if uart.any():
            print("[boot] Grove is responding, UART OK")
            led.value(1)
            time.sleep_ms(300)
            led.value(0)
            return True
        time.sleep_ms(50)

    print("[boot] No response from Grove -- check wiring on GP4/GP5")
    for _ in range(10):
        led.value(1)
        time.sleep_ms(100)
        led.value(0)
        time.sleep_ms(100)
    return False


def handle_invoke(data):
    global last_detect_ms
    classes = data.get("classes", [])
    perf    = data.get("perf", [])

    if not classes:
        print(".", end="")
        signal_pin.value(0)
        return

    top        = max(classes, key=lambda x: x[0])
    confidence = top[0]
    label      = CLASSES[top[1]] if top[1] < len(CLASSES) else f"class_{top[1]}"

    if confidence > 0:
        last_detect_ms = time.ticks_ms()

        if label in IGNORED_CLASSES:
            print(f"\n[ignored]  {label}  confidence={confidence}%  (no motor trigger)")
            signal_pin.value(0)
        else:
            print(f"\n[detected] {label}  confidence={confidence}%")
            signal_pin.value(1)

        for score, idx in sorted(classes, key=lambda x: -x[0]):
            if score > 0:
                name = CLASSES[idx] if idx < len(CLASSES) else f"class_{idx}"
                bar  = "#" * (score // 10)
                print(f"  {name:<15} {score:>3}%  {bar}")
        if perf and len(perf) >= 3:
            print(f"  perf: {perf[0]}ms pre  {perf[1]}ms inference  {perf[2]}ms post")
    else:
        print(".", end="")
        signal_pin.value(0)


def update_led():
    global led_state, last_led_ms
    now       = time.ticks_ms()
    detecting = time.ticks_diff(now, last_detect_ms) < DETECT_TIMEOUT
    if detecting:
        if time.ticks_diff(now, last_led_ms) >= LED_FLASH_MS:
            led_state = not led_state
            led.value(1 if led_state else 0)
            last_led_ms = now
    elif led_state:
        led_state = False
        led.value(0)
        signal_pin.value(0)


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    global buf

    print("Grove Vision AI V2 -- Recycle Classifier")
    print(f"Classes: {', '.join(CLASSES)}")
    print(f"Ignored: {', '.join(IGNORED_CLASSES)}")
    print()

    signal_pin.value(0)

    print("[boot] Starting in 5 seconds...")
    for i in range(5, 0, -1):
        print(f"  {i}...")
        time.sleep(1)

    if not boot_check():
        print("[boot] Halting. Fix connection and reset.")
        while True:
            time.sleep_ms(1000)

    print("[host] Running. Point camera at a recyclable.\n")

    while True:
        if uart.any():
            chunk = uart.read(uart.any())
            if chunk:
                buf += chunk

        while b"\n" in buf:
            raw_line, buf = buf.split(b"\n", 1)
            try:
                line = raw_line.decode("utf-8").strip()
            except Exception:
                continue
            if not line:
                continue
            parsed = parse_line(line)
            if parsed is None:
                continue

            name, code, data = parsed

            if name == "INVOKE" and code == 0 and data.get("classes") is not None:
                handle_invoke(data)

        update_led()


main()