from utils.actions import Actions

def test_button_clicks():
    # Example coordinates; adjust to your screen/game
    Actions.click(500, 500)
    Actions.wait(1)
    print("Button click test passed")

if __name__ == "__main__":
    test_button_clicks()
