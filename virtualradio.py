from nicegui import ui

#forces square corners
ui.add_css('''
    /* Cards, buttons, inputs, chips, badges, dialogs, menus, selects, toggles, sliders, etc. */
    .q-card,
    .q-btn,
    .q-input,
    .q-chip,
    .q-badge,
    .q-dialog,
    .q-menu,
    .q-select,
    .q-toggle,
    .q-checkbox,
    .q-radio,
    .q-slider,
    .q-range,
    .q-item,
    .q-list,
    .q-expansion-item,
    .q-stepper,
    .q-tab,
    .q-tabs,
    .q-toolbar,
    .q-banner,
    .q-tooltip,
    .q-popup-edit,
    /* Catch-all: force any remaining rounded elements square */
    [class*="rounded"],
    [style*="border-radius"] {
        border-radius: 0 !important;
    }
''')

#frequency
with ui.row().classes('w-full justify-end'):
    with ui.card().classes('relative right-2'):
        ui.label('Frequency:').classes('relative top-2')

ui.button('Click me!', on_click=lambda: ui.notify('Hi from Rose!')).props('color=primary')
name_input=ui.input(label='Enter your name',placeholder='Type here!')

ui.button('Say Hello',on_click=lambda:ui.notify(f'Hello,{name_input.value}'))

ui.select(
    ['Option 1','Option 2'],label='Pick a option',value='Option 1'
)

if __name__ in {'__main__','__mp_main__'}:
    ui.run(
        title='Hello World',native=True,reload=True
    )