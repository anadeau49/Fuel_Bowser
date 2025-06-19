import sys
import sdl2
import sdl2.ext

def main():
    # Initialize SDL2’s video subsystem
    if sdl2.SDL_Init(sdl2.SDL_INIT_VIDEO) != 0:
        print("SDL_Init Error:", sdl2.SDL_GetError().decode())
        return 1

    # Create a window (800×600, shown, centered)
    window = sdl2.SDL_CreateWindow(
        b"SDL2 Test Window",
        sdl2.SDL_WINDOWPOS_CENTERED,
        sdl2.SDL_WINDOWPOS_CENTERED,
        800, 600,
        sdl2.SDL_WINDOW_SHOWN
    )
    if not window:
        print("SDL_CreateWindow Error:", sdl2.SDL_GetError().decode())
        sdl2.SDL_Quit()
        return 1

    # Event loop: keep window open until closed
    running = True
    event = sdl2.SDL_Event()
    while running:
        while sdl2.SDL_PollEvent(event):
            if event.type == sdl2.SDL_QUIT:
                running = False
        sdl2.SDL_Delay(16)  # ~60 FPS delay

    # Clean up
    sdl2.SDL_DestroyWindow(window)
    sdl2.SDL_Quit()
    return 0

if __name__ == "__main__":
    sys.exit(main())
