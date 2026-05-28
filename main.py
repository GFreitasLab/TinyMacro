from time import perf_counter, sleep
from threading import Thread

from pynput import keyboard, mouse
from pynput.keyboard import Key, KeyCode
from pynput.mouse import Button

recording = False
start_time = 0
keys = []


def on_click(x: int, y: int, button: Button, pressed: bool) -> None:
    global keys, start_time

    status = "click_down" if pressed else "click_up"
    time = perf_counter() - start_time
    start_time = perf_counter()

    if recording:
        keys.append([time, status, button, (x, y)])


def on_scroll(x: int, y: int, dx: int, dy: int) -> None:
    global keys, start_time

    time = perf_counter() - start_time
    start_time = perf_counter()

    if recording:
        keys.append([time, "scroll", (dx, dy)])


def on_press(key: Key | KeyCode) -> bool | None:
    global recording, keys, start_time

    time = perf_counter() - start_time
    start_time = perf_counter()

    match key:
        case Key.f8:
            recording = not recording
            if recording:
                keys.clear()
                start_time = perf_counter()
                print("Recording Started")
            else:
                print("Recording Stopped")

        case Key.f9:
            print("Running Macro")
            thread = Thread(target=run)
            thread.start()

        case Key.f10:
            print("Finishing Listeners")
            return False

        case _:
            keys.append([time, "key_pressed", key])


def on_release(key: Key | KeyCode) -> bool | None:
    global recording, keys, start_time

    time = perf_counter() - start_time
    start_time = perf_counter()

    keys.append([time, "key_released", key])


def run():
    copy_keys = keys.copy()
    mouse_controller = mouse.Controller()
    keyboard_controller = keyboard.Controller()
    
    for key in copy_keys:
        sleep(key[0])

        match key[1]:
            case "click_down":
                mouse_controller.position = key[3]
                mouse_controller.click(key[2])

            case "click_up":
                mouse_controller.position = key[3]
                mouse_controller.release(key[2])

            # TODO: Fazer o case do Scroll
                
            case "key_pressed":
                keyboard_controller.press(key[2])
            
            case "key_released":
                keyboard_controller.release(key[2])


if __name__ == "__main__":
    print("Press F8 to start/stop recording, F9 to Run, F10 to exit script")

    with (
        keyboard.Listener(on_press=on_press, on_release=on_release) as k_listener,
        mouse.Listener(on_click=on_click, on_scroll=on_scroll) as m_listener,
    ):
        k_listener.join()