from time import perf_counter

from pynput import keyboard, mouse
from pynput.keyboard import Key, KeyCode
from pynput.mouse import Button

recording = False
start_time = 0
keys = []


def on_click(x: int, y: int, button: Button, pressed: bool) -> None:
    global keys

    status = "click_down" if pressed else "click_up"
    click_type = "right" if button == Button.right else "left"
    time = perf_counter() - start_time

    if recording and pressed:
        keys.append([time, status, click_type, (x, y)])


def on_scroll(x: int, y: int, dx: int, dy: int) -> None:
    global keys

    status = f"scroll_{'down' if dy < 0 else 'up'}"
    time = perf_counter() - start_time

    if recording:
        keys.append([time, status, (x, y)])


def on_press(key: Key | KeyCode) -> bool | None:
    global recording, keys, start_time

    time = perf_counter() - start_time

    match key:
        case Key.f8:
            recording = not recording
            if recording:
                keys.clear()
                start_time = perf_counter()
                print("Recording Started")
            else:
                print("Recording Stopped")

        case Key.f10:
            print("Finishing Listeners")
            return False

        case _:
            keys.append([time, "key_pressed", key])


if __name__ == "__main__":
    print("Press F8 to start/stop recording, F9 to Run, F10 to exit script")

    with (
        keyboard.Listener(on_press=on_press) as k_listener,
        mouse.Listener(on_click=on_click, on_scroll=on_scroll) as m_listener,
    ):
        k_listener.join()

    print(keys)
    print("End.")
