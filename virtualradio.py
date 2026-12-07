from nicegui import ui,app
import ctypes
import time
from ctypes import wintypes

#forces square corners
ui.add_css('''
    
   body{
   background-color: transparent !important;
    }
''')

ui.query('body').style('font-family: "Century Gothic", sans-serif;')
#workaround to get transparency

app.native.window_args['transparent'] = True

def make_window_transparent():

    time.sleep(0.5)

    user32 = ctypes.windll.user32

    hwnd = user32.FindWindowW(None, 'Virtual Radio')
    if not hwnd:
        print("Window not found!")
        return

    
    # WS_EX_LAYERED allows the window to be transparent
    GWL_EXSTYLE = -20
    WS_EX_LAYERED = 0x80000
    LWA_ALPHA = 0x2

    #layered style to the window
    style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
    user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style | WS_EX_LAYERED)

    
    #200 keeps it clickable.
    user32.SetLayeredWindowAttributes(hwnd, 0, 180, LWA_ALPHA)
    


#frequency

with ui.row().classes():
    ui.label('Frequency:').classes('justify-between relative top-3')
    ui.input().props('rounded outlined dense')



ui.timer(1.0, make_window_transparent, once=True)

if __name__ in {'__main__','__mp_main__'}:
    ui.run(
        title='Virtual Radio',native=True,reload=True
    )