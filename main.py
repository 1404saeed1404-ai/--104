def on_button_pressed_a():
    for index in range(100):
        basic.show_number(0)
        basic.show_number(1)
        basic.show_string("Saeed & Fahad")
    basic.clear_screen()
input.on_button_pressed(Button.A, on_button_pressed_a)
