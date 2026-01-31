from nicegui import ui

@ui.page('/')
def main():
    ui.label('NATIVE TEST WINDOW').classes('text-2xl font-bold')
    ui.button('CLOSE', on_click=ui.download) # Just a placeholder interactive element

ui.run(native=True, port=8260, reload=False)
